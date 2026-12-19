"""Verify product archives and a clean installation outside the source checkout."""

import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import zipfile
from configparser import ConfigParser
from email.parser import Parser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*command: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    """Run an artifact check with explicit arguments and failure propagation."""
    return subprocess.run(
        command,
        cwd=cwd,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=True,
    )


def _verify_wheel(wheel: Path, version: str, sdk_version: str) -> None:
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        if "gz_mcp_lsp/py.typed" not in names:
            raise ValueError("Wheel is missing the typing marker")
        if "gz_mcp_lsp/cli.py" not in names:
            raise ValueError("Wheel is missing its CLI module")
        for notice in ("LICENSE", "NOTICE"):
            if f"gz_mcp_lsp-{version}.dist-info/licenses/{notice}" not in names:
                raise ValueError(f"Wheel is missing {notice}")
        if any(name.startswith(("skills_first_starter/", "tests/", "tools/")) for name in names):
            raise ValueError("Wheel includes starter runtime or development files")
        info = archive.read(f"gz_mcp_lsp-{version}.dist-info/METADATA").decode()
        entries = ConfigParser()
        entry_path = f"gz_mcp_lsp-{version}.dist-info/entry_points.txt"
        if entry_path not in names:
            raise ValueError("Missing CLI entry point")
        entries.read_string(archive.read(entry_path).decode("utf-8"))
        if "console_scripts" not in entries or dict(entries["console_scripts"]) != {
            "gz-mcp-lsp": "gz_mcp_lsp.cli:main"
        }:
            raise ValueError("Unexpected CLI entry points")
        message = Parser().parsestr(info)
        if message["Name"] != "gz-mcp-lsp" or message["Version"] != version:
            raise ValueError("Unexpected distribution identity")
        requirements = message.get_all("Requires-Dist", [])
        normalized = [re.sub(r"\s+", "", item).lower() for item in requirements]
        if len(normalized) != 1 or normalized[0] not in {
            f"mcp=={sdk_version}",
            f"mcp(=={sdk_version})",
        }:
            raise ValueError(f"Unexpected runtime dependencies; require exactly mcp=={sdk_version}")


def verify_archives(wheel: Path, sdist: Path, version: str, sdk_version: str) -> None:
    """Reject wrong product identity, unintended dependencies and development leakage."""
    _verify_wheel(wheel, version, sdk_version)
    with tarfile.open(sdist) as archive:
        names = archive.getnames()
        for notice in ("LICENSE", "NOTICE"):
            if f"gz_mcp_lsp-{version}/{notice}" not in names:
                raise ValueError(f"Source archive is missing {notice}")
        if any("/.venv/" in name for name in names):
            raise ValueError("Source archive contains a development environment")
        runtime_source = "src/gz_mcp_lsp/cli.py"
        if f"gz_mcp_lsp-{version}/{runtime_source}" not in names:
            raise ValueError(f"Source archive is missing {runtime_source}")
        if not any(name.endswith("/tests/README.md") for name in names):
            raise ValueError("Source archive lost the explicit product-test status")


def main() -> None:
    """Check metadata, archives and an isolated noneditable installed import."""
    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    project = metadata["project"]
    version = project["version"]
    dependencies = project["dependencies"]
    if len(dependencies) != 1 or not re.fullmatch(r"mcp==[0-9]+\.[0-9]+\.[0-9]+", dependencies[0]):
        raise ValueError("Declare exactly one pinned official MCP runtime dependency")
    sdk_version = dependencies[0].removeprefix("mcp==")
    wheel = ROOT / "dist" / f"gz_mcp_lsp-{version}-py3-none-any.whl"
    sdist = ROOT / "dist" / f"gz_mcp_lsp-{version}.tar.gz"
    verify_archives(wheel, sdist, version, sdk_version)
    with tempfile.TemporaryDirectory(prefix="gz-mcp-lsp-wheel-") as temporary:
        directory = Path(temporary)
        environment = directory / "env"
        run("uv", "venv", "--python", sys.executable, str(environment), cwd=directory)
        scripts = environment / ("Scripts" if os.name == "nt" else "bin")
        python = scripts / ("python.exe" if os.name == "nt" else "python")
        run("uv", "pip", "install", "--python", str(python), str(wheel), cwd=directory)
        result = run(
            str(python),
            "-I",
            "-c",
            "import gz_mcp_lsp, importlib.metadata, json, mcp.server.mcpserver; "
            "print(json.dumps({'origin': gz_mcp_lsp.__file__, "
            "'version': importlib.metadata.version('gz-mcp-lsp'), "
            "'sdk_version': importlib.metadata.version('mcp')}))",
            cwd=directory,
        )
        command = scripts / ("gz-mcp-lsp.exe" if os.name == "nt" else "gz-mcp-lsp")
        run(str(command), "--help", cwd=directory)
        invalid = subprocess.run(
            [str(python), "-I", "-m", "gz_mcp_lsp", "--config", str(directory / "missing.json")],
            cwd=directory,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
            timeout=30,
        )
        if invalid.returncode != 2 or invalid.stdout:
            raise ValueError("Installed CLI did not reject missing configuration cleanly")
        if json.loads(invalid.stderr)["error"]["code"] != "INVALID_INPUT":
            raise ValueError("Installed CLI did not return its typed configuration error")
        installed = json.loads(result.stdout)
        if installed["version"] != version:
            raise ValueError("Installed version differs from metadata")
        if installed["sdk_version"] != sdk_version:
            raise ValueError("Installed SDK version differs from the reviewed requirement")
        if not Path(installed["origin"]).is_relative_to(environment):
            raise ValueError("Import did not originate from the clean environment")
    print(
        "Wheel/sdist identity and isolated installed import passed; no runtime capability tested."
    )


if __name__ == "__main__":
    main()
