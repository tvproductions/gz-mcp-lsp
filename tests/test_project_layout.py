"""Enforce the standalone package layout and direct runtime declarations."""

import ast
import sys
import tomllib
import unittest
from importlib.metadata import distribution
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_OWNERS = {"mcp": "mcp"}


def imported_modules(source: str, filename: str) -> set[str]:
    modules: set[str] = set()
    for node in ast.walk(ast.parse(source, filename=filename)):
        if isinstance(node, ast.Import):
            modules.update(alias.name.partition(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules.add(node.module.partition(".")[0])
    return modules


def verify_declarations(modules: set[str], package: str, declared: set[str]) -> None:
    external = modules - sys.stdlib_module_names - {package}
    unknown = external - RUNTIME_OWNERS.keys()
    if unknown:
        raise ValueError(f"No runtime distribution mapping for {sorted(unknown)}")
    missing = {RUNTIME_OWNERS[module] for module in external} - declared
    if missing:
        raise ValueError(f"Missing direct runtime declarations for {sorted(missing)}")


class ProjectLayoutTests(unittest.TestCase):
    def test_installed_package_layout_has_one_root_distribution(self) -> None:
        config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        project = config["project"]
        self.assertRegex(project["name"], r"\A[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
        self.assertEqual(config["build-system"]["build-backend"], "uv_build")
        self.assertNotIn("workspace", config["tool"]["uv"])
        self.assertEqual(project["scripts"], {"gz-mcp-lsp": "gz_mcp_lsp.cli:main"})
        package = ROOT / "src" / project["name"].replace("-", "_")
        self.assertEqual(
            {directory for directory in (ROOT / "src").iterdir() if directory.is_dir()},
            {package},
        )
        for filename in ("__init__.py", "cli.py", "py.typed"):
            self.assertTrue((package / filename).is_file(), f"Missing package file {filename}")
        for filename in ("ruff.toml", ".ruff.toml", "ty.toml"):
            self.assertFalse((ROOT / filename).exists(), f"Competing tool configuration {filename}")

    def test_runtime_imports_are_owned_by_direct_declarations(self) -> None:
        config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        package = config["project"]["name"].replace("-", "_")
        requirements = config["project"]["dependencies"]
        for requirement in requirements:
            self.assertRegex(requirement, r"\Amcp==[0-9]+\.[0-9]+\.[0-9]+\Z")
        declared = {requirement.partition("==")[0] for requirement in requirements}
        self.assertEqual(declared, {"mcp"})
        self.assertEqual(distribution("mcp").metadata["Name"].lower(), "mcp")
        files = sorted((ROOT / "src" / package).rglob("*.py"))
        self.assertTrue(files, "Runtime source discovery returned no Python files")
        for path in files:
            relative = path.relative_to(ROOT)
            with self.subTest(source=relative):
                modules = imported_modules(path.read_text(encoding="utf-8"), str(relative))
                verify_declarations(modules, package, declared)

    def test_type_checking_import_requires_a_direct_declaration(self) -> None:
        source = "from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n    import mcp.types\n"
        modules = imported_modules(source, "synthetic.py")
        with self.assertRaisesRegex(ValueError, "Missing direct runtime declarations.*mcp"):
            verify_declarations(modules, "gz_mcp_lsp", set())

    def test_unknown_import_and_malformed_source_fail_the_check(self) -> None:
        with self.assertRaisesRegex(ValueError, "No runtime distribution mapping"):
            verify_declarations({"unknown_module"}, "gz_mcp_lsp", {"mcp"})
        with self.assertRaises(SyntaxError):
            imported_modules("import (", "synthetic.py")
