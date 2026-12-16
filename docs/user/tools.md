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
