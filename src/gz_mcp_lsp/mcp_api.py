"""Official SDK composition and strict raw input validation before SDK coercion."""

import json
from collections.abc import AsyncGenerator, Awaitable
from contextlib import asynccontextmanager
from typing import Annotated, Literal, cast

from mcp import types
from mcp.server.context import CallNext, HandlerResult, ServerRequestContext
from mcp.server.mcpserver import MCPServer

from gz_mcp_lsp.config import Config
from gz_mcp_lsp.diagnostics import Diagnostics
from gz_mcp_lsp.documents import Documents
from gz_mcp_lsp.filesystem import Transactions
from gz_mcp_lsp.models import AdapterError, Json, Position, Result, TextEdit
from gz_mcp_lsp.mutations import Mutations
from gz_mcp_lsp.navigation import Navigation
from gz_mcp_lsp.session import Session
from gz_mcp_lsp.workspace import Workspace


def _result(value: Result, *, error: bool = False) -> types.CallToolResult:
    return types.CallToolResult(
        is_error=error,
        structured_content=value,
        content=[types.TextContent(text=json.dumps(value, ensure_ascii=False, allow_nan=False))],
    )


def _error(operation: str, error: AdapterError) -> types.CallToolResult:
    return _result(
        {
            "schema_version": 1,
            "operation": operation,
            "error": {
                "code": error.code,
                "message": error.message,
                "retryable": error.retryable,
                "details": error.details,
            },
        },
        error=True,
    )


def _position_arguments(operation: str, raw: object) -> bool:
    allowed = {"uri", "position"}
    if operation in {"definition", "references"}:
        allowed.add("context_lines")
    if operation == "references":
        allowed.add("include_declaration")
    if not isinstance(raw, dict):
        return False
    value = cast("dict[object, object]", raw)
    if not {"uri", "position"} <= value.keys() or not value.keys() <= allowed:
        return False
    position = value["position"]
    if not (
        isinstance(value["uri"], str)
        and isinstance(position, dict)
        and set(position) == {"line", "character"}
        and all(type(item) is int and item >= 0 for item in position.values())
    ):
        return False
    lines = value.get("context_lines", 0)
    return (
        type(lines) is int
        and 0 <= lines <= 20
        and type(value.get("include_declaration", False)) is bool
    )


def _closed_object(**properties: Json) -> dict[str, Json]:
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def _mutation_schema(name: str) -> dict[str, Json]:
    token: Json = {"type": "string", "pattern": "^[0-9a-f]{64}$", "minLength": 64, "maxLength": 64}
    offset: Json = {"type": "integer", "minimum": 0}
    position = _closed_object(line=offset, character=offset)
    fields: dict[str, Json] = {"action": {"const": "preview"}, "uri": {"type": "string"}}
    if name == "rename_symbol":
        fields.update(position=position, new_name={"type": "string", "minLength": 1})
    elif name == "edit_file":
        span = _closed_object(start=position, end=position)
        edit = _closed_object(range=span, new_text={"type": "string"})
        fields.update(expected_hash=token, edits={"type": "array", "items": edit})
    else:
        raise ValueError("Unknown mutation tool")
    apply = _closed_object(action={"const": "apply"}, plan_id=token)
    return {"type": "object", "oneOf": [_closed_object(**fields), apply]}


class _AdapterServer(MCPServer):
    async def list_tools(self) -> list[types.Tool]:
        """Describe the flat tagged calls enforced by the raw-argument middleware."""
        tools = await super().list_tools()
        for tool in tools:
            if tool.name in {"rename_symbol", "edit_file"}:
                tool.input_schema = _mutation_schema(tool.name)
        return tools


def _mutation_arguments(name: str, raw: object) -> bool:
    if not isinstance(raw, dict):
        return False
    value = cast("dict[object, object]", raw)
    action = value.get("action")
    if action == "apply":
        return set(value) == {"action", "plan_id"} and isinstance(value["plan_id"], str)
    uri = value.get("uri")
    if action != "preview" or not isinstance(uri, str):
        return False
    if name == "rename_symbol":
        return (
            set(value) == {"action", "uri", "position", "new_name"}
            and isinstance(value["new_name"], str)
            and _position_arguments("hover", {"uri": uri, "position": value["position"]})
        )
    edits = value.get("edits")
    if (
        set(value) != {"action", "uri", "edits", "expected_hash"}
        or not isinstance(value["expected_hash"], str)
        or not isinstance(edits, list)
    ):
        return False
    return all(_edit_arguments(uri, edit) for edit in edits)


def _edit_arguments(uri: str, raw: object) -> bool:
    if not isinstance(raw, dict):
        return False
    edit = cast("dict[object, object]", raw)
    if set(edit) != {"range", "new_text"} or not isinstance(edit["new_text"], str):
        return False
    span = edit["range"]
    if not isinstance(span, dict) or set(span) != {"start", "end"}:
        return False
    endpoints = cast("dict[object, object]", span)
    return all(
        _position_arguments("hover", {"uri": uri, "position": endpoints[key]})
        for key in ("start", "end")
    )


def _symbol_arguments(name: str, raw: object) -> bool:
    """Validate symbol requests before the SDK can coerce their raw values."""

    if not isinstance(raw, dict):
        return False
    arguments = cast("dict[object, object]", raw)
    if name == "document_symbols":
        return set(arguments) == {"uri"} and isinstance(arguments["uri"], str)
    return (
        "query" in arguments
        and arguments.keys() <= {"query", "resolve"}
        and isinstance(arguments["query"], str)
        and type(arguments.get("resolve", False)) is bool
    )


def _diagnostic_arguments(raw: object) -> bool:
    """Keep diagnostic URI and context values strict at the raw MCP boundary."""

    if not isinstance(raw, dict):
        return False
    arguments = cast("dict[object, object]", raw)
    lines = arguments.get("context_lines", 0)
    return (
        "uri" in arguments
        and arguments.keys() <= {"uri", "context_lines"}
        and isinstance(arguments["uri"], str)
        and type(lines) is int
        and 0 <= lines <= 20
    )


async def _strict_arguments(ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult:
    if ctx.method == "tools/call" and ctx.params is not None:
        name = ctx.params.get("name")
        if (
            isinstance(name, str)
            and name in {"document_symbols", "workspace_symbols"}
            and not _symbol_arguments(name, ctx.params.get("arguments"))
        ):
            return _error(name, AdapterError("INVALID_INPUT", "Invalid symbol arguments"))
        if (
            isinstance(name, str)
            and name in {"rename_symbol", "edit_file"}
            and not _mutation_arguments(name, ctx.params.get("arguments"))
        ):
            return _error(name, AdapterError("INVALID_INPUT", "Invalid tagged mutation arguments"))
        if name == "diagnostics" and not _diagnostic_arguments(ctx.params.get("arguments")):
            return _error(
                "diagnostics", AdapterError("INVALID_INPUT", "Invalid diagnostic arguments")
            )
        if (
            isinstance(name, str)
            and name in {"hover", "definition", "references", "implementations"}
            and not _position_arguments(name, ctx.params.get("arguments"))
        ):
            return _error(
                name, AdapterError("INVALID_INPUT", "Invalid exact-position tool arguments")
            )
    return await call_next(ctx)


async def _run(operation: str, task: Awaitable[Result]) -> types.CallToolResult:
    try:
        value = await task
        if operation in {"rename_symbol", "edit_file"}:
            value = value | {"operation": operation}
        return _result(value)
    except AdapterError as error:
        return _error(operation, error)
    except Exception:
        return _error(operation, AdapterError("PROTOCOL_ERROR", "Semantic operation failed"))


def _read_annotations() -> types.ToolAnnotations:
    return types.ToolAnnotations(read_only_hint=True, destructive_hint=False, open_world_hint=False)


def create_server(config: Config, session: Session) -> MCPServer:
    """Bind one Documents coordinator and one owned session to the SDK lifespan."""

    documents = Documents(Workspace(config), session)
    navigation = Navigation(documents, session)
    diagnostic_service = Diagnostics(documents, session)
    transactions = Transactions(config, documents.workspace)
    mutations = Mutations(config, documents, session, transactions)

    @asynccontextmanager
    async def lifespan(server: MCPServer) -> AsyncGenerator[dict[str, Json]]:
        await mutations.start()
        await documents.start()
        async with session:
            try:
                yield {}
            finally:
                await documents.close()

    server = _AdapterServer(
        "gz-mcp-lsp",
        version="0.4.0",
        lifespan=lifespan,
        log_level="WARNING",
        instructions="Use exact file URIs and zero-based UTF-16 identifier positions.",
        middleware=[_strict_arguments],
    )

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def hover(
        uri: str, position: Position
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Inspect original hover text at an exact saved-file position."""
        return await _run("hover", navigation.hover(uri, position))

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def definition(
        uri: str, position: Position, context_lines: int = 0
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Resolve exact identifier definitions with complete authorized declaration source."""
        return await _run("definition", navigation.definition(uri, position, context_lines))

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def references(
        uri: str, position: Position, include_declaration: bool = False, context_lines: int = 0
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """List complete exact-position references and optional saved source context."""
        return await _run(
            "references", navigation.references(uri, position, include_declaration, context_lines)
        )

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def diagnostics(
        uri: str, context_lines: int = 0
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Pull the full current diagnostics list for a saved file, with identity provenance."""
        return await _run("diagnostics", diagnostic_service.diagnostics(uri, context_lines))

    annotations = types.ToolAnnotations(
        read_only_hint=False, destructive_hint=True, open_world_hint=False
    )

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def document_symbols(uri: str) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """List document symbols with hierarchy and distinct full/identifier ranges."""
        return await _run("document_symbols", navigation.document_symbols(uri))

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def workspace_symbols(
        query: str, resolve: bool = False
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Discover ambiguous names; resolve URI-only symbols only when advertised."""
        return await _run("workspace_symbols", navigation.workspace_symbols(query, resolve))

    @server.tool(annotations=_read_annotations(), structured_output=True)
    async def implementations(
        uri: str, position: Position
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Find ty subclass or member overrides at an exact identifier position."""
        return await _run("implementations", navigation.implementations(uri, position))

    @server.tool(annotations=annotations, structured_output=True)
    async def rename_symbol(
        action: Literal["preview", "apply"],
        uri: str | None = None,
        position: Position | None = None,
        new_name: str | None = None,
        plan_id: str | None = None,
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Preview an exact-position rename or apply its retained plan under operator authority."""
        if action == "apply":
            assert plan_id is not None
            return await _run("rename_symbol", mutations.apply("rename_symbol", plan_id))
        assert uri is not None and position is not None and new_name is not None
        return await _run("rename_symbol", mutations.preview_rename(uri, position, new_name))

    @server.tool(annotations=annotations, structured_output=True)
    async def edit_file(
        action: Literal["preview", "apply"],
        uri: str | None = None,
        edits: list[TextEdit] | None = None,
        expected_hash: str | None = None,
        plan_id: str | None = None,
    ) -> Annotated[types.CallToolResult, dict[str, Json]]:
        """Preview explicit existing-file edits with an exact base hash or apply a retained plan."""
        if action == "apply":
            assert plan_id is not None
            return await _run("edit_file", mutations.apply("edit_file", plan_id))
        assert uri is not None and edits is not None and expected_hash is not None
        return await _run("edit_file", mutations.preview_edit(uri, edits, expected_hash))

    return server
