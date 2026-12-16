"""Full installed CLI contract over real ty using a three-package synthetic fixture."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from mcp import types
from mcp.client import Client
from mcp.client.stdio import StdioServerParameters, get_default_environment

from tests.integration.mutation_support import InstalledMutationCase
from tests.integration.test_mutations import edit_range


class InstalledServerTests(InstalledMutationCase):
    def images(self):
        return {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in self.root.rglob("*")
            if path.is_file()
        }

    async def asyncSetUp(self):
        await super().asyncSetUp()
        self.root = self.root.rename(self.base / "workspace with spaces")
        self.configure(enabled=os.name != "nt")
        self.cli = self.python.with_name("gz-mcp-lsp.exe" if os.name == "nt" else "gz-mcp-lsp")
        shutil.copytree(
            self.checkout / "tests/fixtures/acceptance_workspace", self.root, dirs_exist_ok=True
        )
        shutil.copyfile(
            self.checkout / "tests/fixtures/semantic_workspace/hierarchy.py",
            self.root / "hierarchy.py",
        )
        self.expected = json.loads((self.root / "expected.json").read_text(encoding="utf-8"))
        self.module = self.root / "shared_runtime/__init__.py"
        self.caller = self.root / "package_a/__init__.py"

    def client(self):
        return Client(
            StdioServerParameters(
                command=str(self.cli),
                args=["--config", str(self.settings)],
                cwd=str(self.outside),
            )
        )

    def assert_matching_text(self, response):
        self.assertIsNotNone(response.structured_content)
        self.assertEqual(len(response.content), 1)
        content = response.content[0]
        self.assertIsInstance(content, types.TextContent)
        self.assertEqual(json.loads(content.text), response.structured_content)

    def minimal_settings(self):
        return {
            "schema_version": 1,
            "workspace_root": str(self.root),
            "ty_executable": str(self.ty),
        }

    def sites(self, locations):
        return sorted(
            (item["uri"], item["range"]["start"]["line"], item["range"]["start"]["character"])
            for item in locations
        )

    def assert_catalog(self, tools, previews):
        self.assertCountEqual(
            [tool.name for tool in tools],
            [
                "definition",
                "references",
                "diagnostics",
                "hover",
                "rename_symbol",
                "edit_file",
                "document_symbols",
                "workspace_symbols",
                "implementations",
            ],
        )
        for tool in tools:
            with self.subTest(tool=tool.name):
                annotations = tool.annotations
                if annotations is None:
                    self.fail(f"{tool.name} has no annotations")
                self.assertIs(annotations.read_only_hint, tool.name not in previews)
                self.assertIs(annotations.destructive_hint, tool.name in previews)
                self.assertIs(annotations.open_world_hint, False)
                if tool.name in previews:
                    branches = tool.input_schema["oneOf"]
                    self.assertCountEqual(
                        [branch["properties"]["action"]["const"] for branch in branches],
                        ["preview", "apply"],
                    )
                    for branch in branches:
                        action = branch["properties"]["action"]["const"]
                        required = (
                            previews[tool.name] if action == "preview" else {"action", "plan_id"}
                        )
                        self.assertCountEqual(branch["required"], required)
                        self.assertIs(branch["additionalProperties"], False)

    async def test_runtime_only_origin_and_full_read_contract_with_disabled_mutations(self):
        origin = subprocess.run(
            [
                str(self.python),
                "-I",
                "-c",
                "import gz_mcp_lsp,importlib.util,json,sys; "
                "print(json.dumps({'origin':gz_mcp_lsp.__file__,'prefix':sys.prefix,"
                "'development':[n for n in ('ruff','pre_commit','coverage','tests') if importlib.util.find_spec(n)]}))",
            ],
            cwd=self.outside,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=True,
            timeout=20,
        )
        installed = json.loads(origin.stdout)
        self.assertEqual(installed["development"], [])
        clean_environment_root = Path(installed["prefix"]).resolve()
        self.assertTrue(clean_environment_root.is_relative_to(self.outside))
        self.assertFalse(self.outside.is_relative_to(self.checkout))
        self.assertTrue(Path(installed["origin"]).resolve().is_relative_to(clean_environment_root))
        self.assertTrue(self.cli.resolve().is_relative_to(clean_environment_root))
        self.assertTrue(self.cli.is_file())
        settings = self.minimal_settings() | {
            "workspace_root": str(self.root / ".." / self.root.name)
        }
        self.settings.write_text(json.dumps(settings), encoding="utf-8")
        previews = self.mutation_previews()
        before = self.images()
        async with self.client() as client:
            self.assert_catalog((await client.list_tools()).tools, previews)
            query = {"uri": self.caller.as_uri(), "position": {"line": 2, "character": 9}}
            response = await client.call_tool("definition", query)
            self.assertFalse(response.is_error)
            self.assert_matching_text(response)
            definition = response.structured_content
            self.assertEqual(definition["position_encoding"], "utf-16")
            self.assertTrue(definition["complete"])
            self.assertIn("documents", definition)
            self.assertIn("workspace_generation", definition)
            target = definition["result"]["locations"][0]
            self.assertEqual(target["uri"], self.module.as_uri())
            self.assertEqual(target["selection_range"]["start"], {"line": 0, "character": 4})
            self.assertEqual(
                target["source"]["text"],
                "def run_shared_cli(value: int) -> int:\n    return value + 1",
            )
            for include in (False, True):
                references = await self.call(
                    client,
                    "references",
                    {
                        "uri": self.module.as_uri(),
                        "position": {"line": 0, "character": 4},
                        "include_declaration": include,
                    },
                )
                expected = [
                    ((self.root / item["file"]).as_uri(), item["line"], item["character"])
                    for item in self.expected["calls"]
                ]
                if include:
                    expected += [
                        ((self.root / item["file"]).as_uri(), item["line"], item["character"])
                        for item in self.expected["imports"]
                    ]
                    expected += [(self.module.as_uri(), 0, 4)]
                self.assertEqual(self.sites(references["result"]["locations"]), sorted(expected))
            hover = await self.call(client, "hover", query)
            self.assertIn("run_shared_cli", str(hover["result"]["contents"]))
            diagnostics = await self.call(client, "diagnostics", {"uri": self.caller.as_uri()})
            self.assertEqual(diagnostics["result"]["items"], [])
            symbols = await self.call(client, "document_symbols", {"uri": self.module.as_uri()})
            self.assertEqual(symbols["result"]["symbols"][0]["name"], "run_shared_cli")
            search = await self.call(client, "workspace_symbols", {"query": "run_shared_cli"})
            self.assertEqual(
                {item["uri"] for item in search["result"]["symbols"]},
                {self.module.as_uri(), (self.root / "decoy.py").as_uri()},
            )
            implementations = await self.call(
                client,
                "implementations",
                {
                    "uri": (self.root / "hierarchy.py").as_uri(),
                    "position": {"line": 4, "character": 8},
                },
            )
            self.assertEqual(
                [item["range"]["start"]["line"] for item in implementations["result"]["locations"]],
                [4, 9, 14],
            )
            for name, preview in previews.items():
                for arguments in (preview, {"action": "apply", "plan_id": "0" * 64}):
                    with self.subTest(tool=name, action=arguments["action"]):
                        response = await client.call_tool(name, arguments)
                        self.assertTrue(response.is_error)
                        self.assert_matching_text(response)
                        self.assertEqual(
                            response.structured_content["error"]["code"], "MUTATIONS_DISABLED"
                        )
        self.assertEqual(before, self.images())
        self.assertFalse(self.state.exists())

    def test_startup_rejects_invalid_settings_and_missing_executable(self):
        settings_cases = (
            {"unknown": True},
            {"mutations": {"enabled": "false"}},
            {"ty_executable": str(self.base / "absent ty")},
        )
        for overrides in settings_cases:
            with self.subTest(overrides=list(overrides)):
                settings = self.minimal_settings() | overrides
                self.settings.write_text(json.dumps(settings), encoding="utf-8")
                launch = subprocess.run(
                    [str(self.cli), "--config", str(self.settings)],
                    cwd=self.outside,
                    env=get_default_environment(),
                    input="",
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    check=False,
                    timeout=20,
                )
                self.assertEqual(launch.returncode, 2, launch.stderr)
                self.assertEqual(launch.stdout, "")
                error = json.loads(launch.stderr)["error"]
                self.assertEqual(error["code"], "INVALID_INPUT")
                self.assertIsInstance(error["message"], str)

    def mutation_previews(self):
        return {
            "rename_symbol": {
                "action": "preview",
                "uri": self.module.as_uri(),
                "position": {"line": 0, "character": 4},
                "new_name": "renamed_cli",
            },
            "edit_file": {
                "action": "preview",
                "uri": self.module.as_uri(),
                "expected_hash": hashlib.sha256(self.module.read_bytes()).hexdigest(),
                "edits": [edit_range(1, 19, 1, 20, "2")],
            },
        }

    async def test_enabled_mutations_reject_null_for_each_required_field(self):
        if sys.platform not in {"darwin", "linux"}:
            self.skipTest("Requires the installed POSIX mutation profile")
        before = self.images()
        async with self.client() as client:
            for tool, preview in self.mutation_previews().items():
                valid = await client.call_tool(tool, preview)
                self.assertFalse(valid.is_error, valid.content)
                self.assert_matching_text(valid)
                apply = {
                    "action": "apply",
                    "plan_id": valid.structured_content["result"]["plan_id"],
                }
                for arguments in (preview, apply):
                    for field in arguments:
                        with self.subTest(tool=tool, action=arguments["action"], field=field):
                            response = await client.call_tool(tool, arguments | {field: None})
                            self.assertTrue(response.is_error)
                            self.assert_matching_text(response)
                            self.assertEqual(
                                response.structured_content["error"]["code"], "INVALID_INPUT"
                            )
        self.assertEqual(before, self.images())

    async def test_both_mutations_change_only_expected_package_bytes(self):
        if os.name == "nt":
            self.skipTest(
                "POSIX installed writes; Windows disabled/unsupported denials run separately"
            )
        before = {
            p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*.py")
        }
        async with self.client() as client:
            preview = await self.call(
                client,
                "rename_symbol",
                {
                    "action": "preview",
                    "uri": self.module.as_uri(),
                    "position": {"line": 0, "character": 4},
                    "new_name": "renamed_cli",
                },
            )
            self.assertEqual(
                {item["uri"] for item in preview["result"]["files"]},
                {
                    self.module.as_uri(),
                    *((self.root / item["file"]).as_uri() for item in self.expected["calls"]),
                },
            )
            self.assertEqual(
                before,
                {
                    p.relative_to(self.root).as_posix(): p.read_bytes()
                    for p in self.root.rglob("*.py")
                },
            )
            applied = await self.apply(client, preview["result"]["plan_id"], "rename_symbol")
            self.assertEqual(applied["result"]["status"], "committed")
            for name, content in before.items():
                expected = (
                    content
                    if name in ("decoy.py", "hierarchy.py")
                    else content.replace(b"run_shared_cli", b"renamed_cli")
                )
                self.assertEqual((self.root / name).read_bytes(), expected)
            edited = await self.edit(client, self.module, [edit_range(1, 19, 1, 20, "2")])
            self.assertEqual(
                (await self.apply(client, edited["result"]["plan_id"]))["result"]["status"],
                "committed",
            )
            self.assertEqual(
                self.module.read_bytes(),
                b"def renamed_cli(value: int) -> int:\n    return value + 2\n",
            )
            after = await self.call(
                client,
                "definition",
                {"uri": self.caller.as_uri(), "position": {"line": 2, "character": 9}},
            )
            self.assertIn("return value + 2", after["result"]["locations"][0]["source"]["text"])
