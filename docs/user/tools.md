# Tool reference

Use an absolute local file URI such as `file:///tmp/example/main.py` for
`uri`. Positions use zero-based line and UTF-16 character offsets. Ranges are
end-exclusive. A full range describes a declaration or occurrence, while a
selection range identifies the selected symbol when the server supplies one.

| Tool | Inputs | Result |
| --- | --- | --- |
| `definition` | `uri`, `position`, optional `context_lines` | Definition locations and saved declaration source when authorized and available. |
| `references` | `uri`, `position`, optional `include_declaration` and `context_lines` | Matching reference locations. Declaration inclusion defaults to false. |
| `diagnostics` | `uri`, optional `context_lines` | The current pull diagnostic results for the saved document. |
| `hover` | `uri`, `position` | Type or signature information in the server's hover response. |
| `document_symbols` | `uri` | The saved document's symbols, with hierarchy when available. |
| `workspace_symbols` | `query`, optional `resolve` | Workspace symbol matches. Resolution requires support advertised by the server. |
| `implementations` | `uri`, `position` | Implementation locations when supported by ty. |
| `rename_symbol` | Preview takes `action`, `uri`, `position`, and `new_name`. Apply takes `action` and `plan_id`. | A reviewed rename plan or an apply receipt. |
| `edit_file` | Preview takes `action`, `uri`, `expected_hash`, and `edits`. Apply takes `action` and `plan_id`. | A reviewed file-edit plan or an apply receipt. |

For mutations, use `action: "preview"` to inspect `result.plan_id`, affected paths,
base and resulting hashes, and the proposed changes. Each direct edit contains
`range` and `new_text` against the original saved file. Send only the action
and plan ID when applying. See [Mutation and recovery](recovery.md).

Tool discovery advertises separate preview and apply request shapes for each
mutation tool. Each rename preview entry in `result.files` includes
`document_version`, the integer version ty requested or `null` for an
unversioned edit. `documents[].version` reports the adapter's synchronized
snapshot version.

Successful tool results use a shared envelope with `schema_version`, `operation`,
`position_encoding`, `result`, `workspace_generation`, `documents`, and `complete`.
Results depend on the saved workspace and server capabilities. Empty matches
can be successful. External targets may appear as locations without source text.

## Errors and retryability

The MCP response carries the same value in `structuredContent` and one JSON
text item. A domain failure sets `isError` to `true` and returns
`schema_version`, `operation`, and `error`. The `error` object has `code`,
`message`, `retryable`, and `details`. Branch on `code` and `retryable`.
The diagnostic `message` wording can change. `details` is usually empty.
A translated ty failure can include a numeric `details.lsp_code`. The adapter
omits the raw ty message and data, source text, tracebacks, and unrelated paths
from domain errors.

| Code | When it occurs | What to do |
| --- | --- | --- |
| `INVALID_INPUT` | A request, position, setting, hash, or edit is invalid, or ty cannot rename the selection. | `false`. Correct the input. |
| `OUTSIDE_WORKSPACE` | A URI falls outside the workspace or writable policy. | `false`. Check the target and operator-authorized roots. |
| `UNSUPPORTED` | The requested capability, platform, filesystem, encoding, scope, or edit shape is unsupported. A ty method-not-found error also maps here. | `false`. Confirm that the configuration and operation are supported. |
| `SOURCE_UNAVAILABLE` | Required saved source or its original bytes are unavailable, unreadable, or unsuitable. | `false`. Restore access to the expected saved file before issuing a new request. |
| `STALE_DOCUMENT` | The source identity or saved generation changed. | `false`. Query again against current source or review a new preview. |
| `WORKSPACE_BUSY` | Admission or workspace coordination refused the operation. | `true` for transient reader or RPC capacity, pending startup recovery, a competing state writer, or a reader drain timeout. `false` for closed or exclusive admission, unavailable document slots, or an unverifiable scope or quota scan. Honor the value returned. |
| `LIMIT_EXCEEDED` | An input, workspace, staging, quota, or transport limit was exceeded. | `false`. Reduce the request or workspace scope, or have the operator qualify a changed limit. |
| `RESULT_LIMIT` | The complete result, preview, or required receipt exceeds the response budget. | `false`. Reduce the query scope or have the operator review the budget. |
| `TIMEOUT` | A request, notification, or workspace scan reached its deadline. | `true` for an RPC request or overall semantic operation. `false` for a saved workspace scan or a notification. For an interrupted apply, follow the recovery procedure. |
| `SERVER_EXITED` | The child, transport, or session became unavailable. | `false`. Re-establish a healthy session and resolve any interrupted apply first. |
| `PROTOCOL_ERROR` | ty rejected the request, sent a malformed reply or frame, or the semantic operation failed unexpectedly. | `false`. Check the supported adapter and ty profile. |
| `MUTATIONS_DISABLED` | The operator disabled mutation authority. | `false`. Honor the configured policy. |
| `PLAN_EXPIRED` | The preview is missing, expired, or belongs to a different tool. | `false`. Check the originating tool and plan ID. If the plan is unavailable, request and review a new preview after resolving any uncertain prior apply. |
| `CONFLICT` | The hash, version, edits, file identity, or write precondition differs from what was expected. | `false`. Resolve the conflict and review a new preview where applicable. |
| `RECOVERY_REQUIRED` | The adapter cannot verify or safely restore transaction state, or mutation admission is locked. | `false`. Stop new mutations and preserve state for operator recovery. |

A successful query can return `null` for hover or an empty collection for a
lookup. Check `isError` and the envelope before interpreting the result. MCP
cancellation, transport loss, and other host protocol failures can end a call
outside the adapter envelope. Startup errors can appear on CLI stderr as JSON
with `error.code` and `error.message`, with exit status 2.

Use `retryable` to decide whether a fresh read may help once the transient
condition clears. For a lost apply response, look up the retained outcome using
the reviewed plan and its originating tool under the existing approval policy.
The retry flag grants no write authority. [Mutation and recovery](recovery.md)
