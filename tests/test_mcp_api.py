"""Actual SDK composition, strict raw arguments and tool outcomes."""

import asyncio
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast
from unittest.mock import AsyncMock, Mock, patch

from jsonschema import Draft202012Validator
from mcp import types
from mcp.client import Client
from mcp.server.context import ServerRequestContext

from gz_mcp_lsp.config import Config
from gz_mcp_lsp.lsp_transport import RpcClient
from gz_mcp_lsp.models import AdapterError, Json
from gz_mcp_lsp.session import Session
from gz_mcp_lsp.workspace import Workspace
from tests.test_documents import FakeSession
from tests.test_lsp_transport import RecordingWriter, frame, unpack


class StubSession(FakeSession):
    """Observe lifecycle without changing production semantic registration."""

    def __init__(self):
        super().__init__()
        self.entered = self.closed = False
        self.capabilities["hoverProvider"] = True

    async def __aenter__(self):
        self.entered = True
        return self

    async def __aexit__(self, *args):
        self.closed = True


class MCPCompositionTests(unittest.IsolatedAsyncioTestCase):
    """The SDK exposes only the implemented production tool."""

    async def test_malformed_tool_name_delegates_to_sdk_validation(self):
        """Product middleware leaves malformed protocol envelopes to the SDK."""
        from gz_mcp_lsp.mcp_api import _strict_arguments

        context = cast(
            "ServerRequestContext", SimpleNamespace(method="tools/call", params={"name": []})
        )
        next_handler = AsyncMock(return_value=types.CallToolResult(content=[]))
        await _strict_arguments(context, next_handler)
        next_handler.assert_awaited_once_with(context)

    async def test_lifespan_schema_hover_and_strict_raw_arguments(self):
        """Typed SDK result includes equivalent JSON text; coercions are rejected."""
        from gz_mcp_lsp.mcp_api import create_server

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            source = root / "main.py"
            source.write_bytes(b"answer = 42\n")
            session = StubSession()
            session.rpc.release.set()
            server = create_server(Config(root, source), cast("Session", session))
            async with Client(server) as client:
                self.assertTrue(session.entered)
                tools = (await client.list_tools()).tools
                self.assertEqual(
                    sorted(tool.name for tool in tools),
                    [
                        "definition",
                        "diagnostics",
                        "document_symbols",
                        "edit_file",
                        "hover",
                        "implementations",
                        "references",
                        "rename_symbol",
                        "workspace_symbols",
                    ],
                )
                assert tools[0].annotations is not None
                self.assertTrue(tools[0].annotations.read_only_hint)
                self.assertIsNotNone(tools[0].output_schema)
                result = await client.call_tool(
                    "hover",
                    {
                        "uri": source.as_uri(),
                        "position": {"line": 0, "character": 2},
                    },
                )
                self.assertFalse(result.is_error)
                self.assertEqual(result.structured_content["operation"], "hover")
                assert isinstance(result.content[0], types.TextContent)
                self.assertEqual(json.loads(result.content[0].text), result.structured_content)
                before = len(session.rpc.notifications)
                for invalid in (
                    {"line": True, "character": 0},
                    {"line": "0", "character": 0},
                    {"line": 0.0, "character": 0},
                    '{"line":0,"character":0}',
                    {"line": 0, "character": 0, "extra": 1},
                ):
                    result = await client.call_tool(
                        "hover", {"uri": source.as_uri(), "position": invalid}
                    )
                    self.assertTrue(result.is_error)
                    self.assertEqual(result.structured_content["error"]["code"], "INVALID_INPUT")
                self.assertEqual(len(session.rpc.notifications), before)
                for name, extra in (
                    ("definition", {"context_lines": True}),
                    ("definition", {"context_lines": 21}),
                    ("references", {"include_declaration": "true"}),
                ):
                    result = await client.call_tool(
                        name,
                        {
                            "uri": source.as_uri(),
                            "position": {"line": 0, "character": 2},
                            **extra,
                        },
                    )
                    self.assertTrue(result.is_error)
                    self.assertEqual(result.structured_content["error"]["code"], "INVALID_INPUT")
                result = await client.call_tool(
                    "diagnostics",
                    {
                        "uri": source.as_uri(),
                        "context_lines": True,
                    },
                )
                self.assertTrue(result.is_error)
                self.assertEqual(result.structured_content["error"]["code"], "INVALID_INPUT")
                result = await client.call_tool("diagnostics", {"uri": source.as_uri()})
                self.assertTrue(result.is_error)
                self.assertEqual(result.structured_content["error"]["code"], "UNSUPPORTED")
            self.assertTrue(session.closed)


class MutationLifecycleTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import asyncio
        import threading
        from dataclasses import replace
        from unittest.mock import patch

        from tests.test_mutations import MemoryTransactions

        temporary = tempfile.TemporaryDirectory(prefix="gz-start-unit-", dir=Path.home())
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name).resolve()
        self.root = self.base / "workspace"
        self.root.mkdir()
        self.source = self.root / "a.py"
        self.source.write_bytes(b"value = 1\n")
        self.session = StubSession()
        self.tx: Any = MemoryTransactions()
        self.config = Config(
            self.root,
            self.source,
            mutations_enabled=True,
            writable_roots=(self.root,),
            state_directory=self.base / "state",
        )
        self.replace = replace
        self.platform = patch("gz_mcp_lsp.mutations.write_platform_supported", return_value=True)
        self.platform_mock = self.platform.start()
        self.addCleanup(self.platform.stop)
        self.factory = patch("gz_mcp_lsp.mcp_api.Transactions", return_value=self.tx, create=True)
        self.factory.start()
        self.addCleanup(self.factory.stop)
        self.started = threading.Event()
        self.release = threading.Event()
        self.addCleanup(self.release.set)
        self.entered = asyncio.Event()

    def server(self, config=None):
        from gz_mcp_lsp.mcp_api import create_server

        return create_server(config or self.config, cast("Session", self.session))

    def assert_tool_payload(self, result, operation, *, is_error):
        self.assertIs(result.is_error, is_error)
        self.assertEqual(len(result.content), 1)
        content = result.content[0]
        self.assertIsInstance(content, types.TextContent)
        assert isinstance(content, types.TextContent)
        payload = result.structured_content
        self.assertEqual(json.loads(content.text), payload)
        self.assertEqual(payload["schema_version"], 1)
        self.assertEqual(payload["operation"], operation)
        return payload

    def assert_domain_error(self, result, operation, code, *, retryable=False, details=None):
        payload = self.assert_tool_payload(result, operation, is_error=True)
        self.assertEqual(set(payload), {"schema_version", "operation", "error"})
        error = payload["error"]
        self.assertEqual(set(error), {"code", "message", "retryable", "details"})
        self.assertEqual(error["code"], code)
        self.assertIs(error["retryable"], retryable)
        self.assertEqual(error["details"], {} if details is None else details)
        self.assertIsInstance(error["message"], str)
        self.assertTrue(error["message"])
        body = result.content[0].text
        for private in (self.source.name, "value = 1", "private-fixture", "Traceback"):
            self.assertNotIn(private, body)

    def hover_arguments(self):
        return {"uri": self.source.as_uri(), "position": {"line": 0, "character": 0}}

    def edit_preview_arguments(self):
        return {
            "action": "preview",
            "uri": self.source.as_uri(),
            "expected_hash": hashlib.sha256(self.source.read_bytes()).hexdigest(),
            "edits": [
                {
                    "range": {
                        "start": {"line": 0, "character": 8},
                        "end": {"line": 0, "character": 9},
                    },
                    "new_text": "9",
                }
            ],
        }

    async def test_domain_outcomes(self):
        hover = self.hover_arguments()
        apply = {"action": "apply", "plan_id": "0" * 64}
        cases = (
            ("INVALID_INPUT", "hover", hover | {"position": {"line": False, "character": 0}}),
            (
                "OUTSIDE_WORKSPACE",
                "hover",
                hover | {"uri": (self.base / "private-fixture.py").as_uri()},
            ),
            ("UNSUPPORTED", "diagnostics", {"uri": hover["uri"]}),
            (
                "SOURCE_UNAVAILABLE",
                "hover",
                hover | {"uri": (self.root / "private-fixture.py").as_uri()},
            ),
            ("PLAN_EXPIRED", "edit_file", apply),
            ("CONFLICT", "edit_file", self.edit_preview_arguments() | {"expected_hash": "0" * 64}),
        )
        async with Client(self.server()) as client:
            for code, name, arguments in cases:
                with self.subTest(code=code):
                    self.assert_domain_error(await client.call_tool(name, arguments), name, code)
            with patch.object(
                self.session.rpc, "request", side_effect=RuntimeError("private-fixture")
            ):
                unexpected = await client.call_tool("hover", hover)
            self.assert_domain_error(unexpected, "hover", "PROTOCOL_ERROR")
            with patch.object(Workspace, "_checked_stat", side_effect=OSError("private-fixture")):
                busy = await client.call_tool("hover", hover)
            self.assert_domain_error(busy, "hover", "WORKSPACE_BUSY")
            clock = Mock(side_effect=[0.0, self.config.request_timeout_seconds + 1])
            with patch("gz_mcp_lsp.workspace.time", SimpleNamespace(monotonic=clock)):
                timed_out = await client.call_tool("hover", hover)
            self.assert_domain_error(timed_out, "hover", "TIMEOUT")
            self.session.state = "FAILED"
            exited = await client.call_tool("hover", hover)
            self.assert_domain_error(exited, "hover", "SERVER_EXITED")
            self.session.state = "READY"

    async def test_result_and_workspace_limits_are_distinct(self):
        payload = b"value = 1\n"
        limits = self.replace(self.config.limits, file_bytes=len(payload), result_bytes=1)
        config = self.replace(self.config, limits=limits)
        self.session.rpc.release.set()
        async with Client(self.server(config)) as client:
            hover = self.hover_arguments()
            result = await client.call_tool("hover", hover)
            self.assert_domain_error(result, "hover", "RESULT_LIMIT")
            self.source.write_bytes(payload + b"# private-fixture\n")
            result = await client.call_tool("hover", hover)
            self.assert_domain_error(result, "hover", "LIMIT_EXCEEDED")

    async def test_reader_capacity_and_semantic_deadline_are_retryable(self):
        limits = self.replace(self.config.limits, in_flight_reads=1)
        config = self.replace(self.config, limits=limits, request_timeout_seconds=1)
        hover = self.hover_arguments()
        async with Client(self.server(config)) as client, asyncio.timeout(10):
            async with asyncio.TaskGroup() as tasks:
                pending = tasks.create_task(client.call_tool("hover", hover))
                await self.session.rpc.started.wait()
                busy = await client.call_tool("hover", hover)
                self.assert_domain_error(busy, "hover", "WORKSPACE_BUSY", retryable=True)
            self.assert_domain_error(pending.result(), "hover", "TIMEOUT", retryable=True)
            self.session.rpc.release.set()
            result = await client.call_tool("hover", hover)
            self.assert_tool_payload(result, "hover", is_error=False)

    async def test_changed_generation_does_not_return_hover_result(self):
        hover = self.hover_arguments()
        async with Client(self.server()) as client, asyncio.timeout(10):
            async with asyncio.TaskGroup() as tasks:
                pending = tasks.create_task(client.call_tool("hover", hover))
                await self.session.rpc.started.wait()
                self.source.write_bytes(b"value = 'changed'\n")
                self.session.rpc.release.set()
            self.assert_domain_error(pending.result(), "hover", "STALE_DOCUMENT")

    async def test_empty_success_and_protocol_error_redaction(self):
        reader = asyncio.StreamReader()
        writer = RecordingWriter()
        rpc = RpcClient(reader, cast("asyncio.StreamWriter", writer), self.config)
        rpc.start()
        self.addAsyncCleanup(rpc.close)
        self.enterContext(patch.object(self.session, "rpc", rpc))
        hover = self.hover_arguments()
        private = "Traceback: /private-fixture/a.py: value = 1"
        cases: tuple[tuple[dict[str, Json], str | None, dict[str, int] | None], ...] = (
            ({"result": None}, None, None),
            (
                {"error": {"code": -32601, "message": private, "data": private}},
                "UNSUPPORTED",
                {"lsp_code": -32601},
            ),
            (
                {"error": {"code": -32603, "message": private, "data": private}},
                "PROTOCOL_ERROR",
                {"lsp_code": -32603},
            ),
            ({"error": {"code": True, "message": private}}, "PROTOCOL_ERROR", None),
        )
        async with Client(self.server()) as client, asyncio.timeout(10):
            for index, (reply, code, details) in enumerate(cases):
                with self.subTest(code=code, case=index):
                    async with asyncio.TaskGroup() as tasks:
                        pending = tasks.create_task(client.call_tool("hover", hover))
                        if index == 0:
                            opened = unpack(await writer.sent.get())
                            self.assertEqual(opened["method"], "textDocument/didOpen")
                        request = unpack(await writer.sent.get())
                        self.assertEqual(request["method"], "textDocument/hover")
                        reader.feed_data(frame({"jsonrpc": "2.0", "id": request["id"], **reply}))
                    result = pending.result()
                    if code is None:
                        value = self.assert_tool_payload(result, "hover", is_error=False)
                        self.assertIsNone(value["result"])
                        self.assertIs(value["complete"], True)
                        self.assertNotIn("error", value)
                    else:
                        self.assert_domain_error(result, "hover", code, details=details)

    async def test_lifespan_recovers_before_mutation_admission(self):
        import asyncio

        from tests.test_mutations import until

        def recover():
            self.started.set()
            if not self.release.wait(10):
                raise AssertionError("Recovery barrier timeout")
            return []

        self.tx.recover = recover

        async def connect():
            async with Client(self.server()):
                self.entered.set()

        pending = asyncio.create_task(connect())
        await until(self.started.is_set)
        self.assertFalse(self.entered.is_set())
        self.assertFalse(self.session.entered)
        self.release.set()
        await pending
        self.assertTrue(self.entered.is_set())

    async def test_recovery_lockout_rejects_all_mutations(self):
        self.tx.recovery = [{"status": "recovery_required"}]
        async with Client(self.server()) as client:
            for name, arguments in (
                (
                    "rename_symbol",
                    {
                        "action": "preview",
                        "uri": self.source.as_uri(),
                        "position": {"line": 0, "character": 0},
                        "new_name": "renamed",
                    },
                ),
                (
                    "edit_file",
                    {
                        "action": "preview",
                        "uri": self.source.as_uri(),
                        "edits": [],
                        "expected_hash": "0" * 64,
                    },
                ),
                ("edit_file", {"action": "apply", "plan_id": "0" * 64}),
                ("rename_symbol", {"action": "apply", "plan_id": "0" * 64}),
            ):
                result = await client.call_tool(name, arguments)
                self.assert_domain_error(result, name, "RECOVERY_REQUIRED")
        self.assertEqual(self.source.read_bytes(), b"value = 1\n")
        self.assertNotIn("apply", self.tx.calls)

    async def test_disabled_or_unsupported_startup_never_restores_source(self):
        for disabled in (True, False):
            self.tx.calls.clear()
            self.platform_mock.return_value = disabled
            config = self.replace(self.config, mutations_enabled=not disabled)
            async with Client(self.server(config)) as client:
                result = await client.call_tool(
                    "edit_file", {"action": "apply", "plan_id": "0" * 64}
                )
                self.assert_domain_error(
                    result,
                    "edit_file",
                    "MUTATIONS_DISABLED" if disabled else "UNSUPPORTED",
                )
            self.assertNotIn("recover", self.tx.calls)
            self.assertEqual(self.source.read_bytes(), b"value = 1\n")

    async def test_mutation_catalog_branches(self):
        uri = self.source.as_uri()
        token = "ab" * 32
        apply = {"action": "apply", "plan_id": token}
        point = {"line": 0, "character": 0}
        span = {"start": point, "end": point}
        edit = {"range": span, "new_text": ""}
        rename = {"action": "preview", "uri": uri, "position": point, "new_name": "Δ"}
        direct = {"action": "preview", "uri": uri, "edits": [edit], "expected_hash": token}

        invalid_rename = [
            rename | {"position": point | {"extra": 1}},
            rename | {"position": point | {"line": -1}},
            rename | {"position": point | {"character": True}},
            rename | {"position": {"line": 0}},
        ]
        invalid_edit = [
            direct | {"edits": [item]}
            for item in (
                edit | {"extra": 1},
                edit | {"new_text": 0},
                {"range": span},
                edit | {"range": {"start": point}},
                edit | {"range": span | {"extra": 1}},
                edit | {"range": span | {"end": point | {"extra": 1}}},
                edit | {"range": span | {"start": point | {"line": -1}}},
            )
        ]
        invalid_tokens = ("a" * 63, "A" * 64, token + "\n")
        cases = (
            ("rename_symbol", rename, invalid_rename),
            (
                "edit_file",
                direct,
                [*invalid_edit, *(direct | {"expected_hash": t} for t in invalid_tokens)],
            ),
        )
        async with Client(self.server()) as client:
            catalog = {tool.name: tool.input_schema for tool in (await client.list_tools()).tools}
            for name, preview, malformed in cases:
                with self.subTest(tool=name):
                    schema = catalog[name]
                    self.assertEqual(schema["type"], "object")
                    self.assertIn("oneOf", schema)
                    self.assertEqual(len(schema["oneOf"]), 2)
                    validator = Draft202012Validator(schema)
                    for valid in (apply, preview):
                        action = valid["action"]
                        matches = [
                            b
                            for b in schema["oneOf"]
                            if b["properties"]["action"]["const"] == action
                        ]
                        self.assertEqual(len(matches), 1)
                        branch = matches[0]
                        self.assertEqual(branch["type"], "object")
                        self.assertEqual(set(branch["properties"]), set(valid))
                        self.assertEqual(set(branch["required"]), set(valid))
                        self.assertIs(branch["additionalProperties"], False)
                        self.assertTrue(validator.is_valid(valid))
                        for key in valid:
                            self.assertFalse(
                                validator.is_valid({k: v for k, v in valid.items() if k != key})
                            )
                            self.assertFalse(validator.is_valid(valid | {key: None}))
                    invalid = [
                        apply | {"uri": uri},
                        preview | {"plan_id": None},
                        *(apply | {"plan_id": t} for t in invalid_tokens),
                        *malformed,
                    ]
                    for arguments in invalid:
                        with self.subTest(arguments=arguments):
                            self.assertFalse(validator.is_valid(arguments))
                            result = await client.call_tool(name, arguments)
                            self.assertTrue(result.is_error)
                            self.assertEqual(
                                result.structured_content["error"]["code"], "INVALID_INPUT"
                            )

    async def test_mutation_annotations_and_mutually_exclusive_raw_fields(self):
        async with Client(self.server()) as client:
            tools = {tool.name: tool for tool in (await client.list_tools()).tools}
            for name in ("edit_file", "rename_symbol"):
                annotations = tools[name].annotations
                assert annotations is not None
                self.assertFalse(annotations.read_only_hint)
                self.assertTrue(annotations.destructive_hint)
                self.assertFalse(annotations.open_world_hint)
                for arguments in (
                    {"action": "apply", "plan_id": "0" * 64, "approved": True},
                    {"action": "apply", "plan_id": "0" * 64, "uri": self.source.as_uri()},
                    {"action": "preview", "uri": self.source.as_uri()},
                ):
                    result = await client.call_tool(name, arguments)
                    self.assertTrue(result.is_error)
                    self.assertEqual(result.structured_content["error"]["code"], "INVALID_INPUT")
            for position in (
                {"line": True, "character": 0},
                {"line": "0", "character": 0},
                {"line": 0.0, "character": 0},
            ):
                result = await client.call_tool(
                    "rename_symbol",
                    {
                        "action": "preview",
                        "uri": self.source.as_uri(),
                        "position": position,
                        "new_name": "renamed",
                    },
                )
                self.assertEqual(result.structured_content["error"]["code"], "INVALID_INPUT")
        self.assertNotIn("apply", self.tx.calls)

    async def test_recovery_exception_is_lockout_not_empty_success(self):
        self.tx.error = AdapterError("RECOVERY_REQUIRED", "Corrupt private state")
        async with Client(self.server()) as client:
            result = await client.call_tool("edit_file", {"action": "apply", "plan_id": "0" * 64})
            self.assertEqual(result.structured_content["error"]["code"], "RECOVERY_REQUIRED")

    async def test_cancel_pending_recovery_releases_owner_and_restart_is_safe(self):
        import asyncio

        from tests.test_mutations import until

        def recover():
            self.started.set()
            if not self.release.wait(10):
                raise AssertionError("Recovery barrier timeout")
            return []

        self.tx.recover = recover

        async def connect():
            async with Client(self.server()):
                self.entered.set()

        pending = asyncio.create_task(connect())
        await until(self.started.is_set)
        pending.cancel()
        await asyncio.sleep(0)
        self.assertFalse(self.session.entered)
        self.release.set()
        with self.assertRaises(asyncio.CancelledError):
            await pending
        self.assertFalse(self.session.entered)
        async with Client(self.server()):
            self.assertTrue(self.session.entered)
        self.assertEqual(self.source.read_bytes(), b"value = 1\n")

    async def previewed_apply_arguments(self, client):
        preview = await client.call_tool("edit_file", self.edit_preview_arguments())
        payload = self.assert_tool_payload(preview, "edit_file", is_error=False)
        return {"action": "apply", "plan_id": payload["result"]["plan_id"]}

    async def test_rollback_is_a_delivered_receipt(self):
        async with Client(self.server()) as client:
            apply = await self.previewed_apply_arguments(client)
            receipt = {
                "schema_version": 1,
                "plan_id": apply["plan_id"],
                "status": "rolled_back",
                "files": [],
            }
            with patch.object(self.tx, "apply", return_value=receipt):
                result = await client.call_tool("edit_file", apply)
            payload = self.assert_tool_payload(result, "edit_file", is_error=False)
            self.assertEqual(payload["action"], "apply")
            self.assertEqual(payload["result"], receipt)
            self.assertEqual(payload["semantic_state"], "invalidated")
            self.assertNotIn("error", payload)
        self.assertEqual(self.source.read_bytes(), b"value = 1\n")

    async def test_committed_receipt_survives_failed_semantic_refresh(self):
        self.tx.paths = {self.source.as_uri(): self.source}
        self.session.rpc.release.set()
        async with Client(self.server()) as client:
            hover = await client.call_tool("hover", self.hover_arguments())
            self.assert_tool_payload(hover, "hover", is_error=False)
            apply = await self.previewed_apply_arguments(client)
            with patch.object(self.session.rpc, "notify", side_effect=OSError("private-fixture")):
                result = await client.call_tool("edit_file", apply)
            payload = self.assert_tool_payload(result, "edit_file", is_error=False)
            self.assertEqual(payload["semantic_state"], "unavailable")
            self.assertEqual(payload["result"]["status"], "committed")
            self.assertNotIn("error", payload)
            self.assertNotIn("private-fixture", str(payload))
            retry = await client.call_tool("edit_file", apply)
            retained = self.assert_tool_payload(retry, "edit_file", is_error=False)
            self.assertEqual(retained["result"], payload["result"])
            self.assertEqual(retained["semantic_state"], "unchanged")
        self.assertEqual(self.tx.calls.count("apply"), 1)
        self.assertEqual(self.source.read_bytes(), b"value = 9\n")

    async def test_sdk_cancelled_apply_retains_receipt_and_does_not_reapply(self):
        from tests.test_mutations import until

        self.tx.paths = {self.source.as_uri(): self.source}
        async with Client(self.server()) as client:
            apply = await self.previewed_apply_arguments(client)
            plan_id = apply["plan_id"]
            self.tx.release.clear()
            self.addCleanup(self.tx.release.set)
            pending = asyncio.create_task(client.call_tool("edit_file", apply))
            await until(self.tx.started.is_set)
            pending.cancel()
            await asyncio.sleep(0)
            self.tx.release.set()
            with self.assertRaises(asyncio.CancelledError):
                await pending
            await until(lambda: plan_id in self.tx.receipts)
            retry = await client.call_tool("edit_file", apply)
            payload = self.assert_tool_payload(retry, "edit_file", is_error=False)
            self.assertEqual(payload["semantic_state"], "unchanged")
            self.assertEqual(payload["result"], self.tx.lookup("edit_file", plan_id))
            self.assertEqual(self.tx.calls.count("apply"), 1)
            self.assertEqual(self.source.read_bytes(), b"value = 9\n")
