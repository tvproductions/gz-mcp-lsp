# Configuration

The executable takes `gz-mcp-lsp --config /absolute/path/to/settings.json`.
Application settings belong in this JSON file. Configure Codex separately in its
native TOML. Required JSON keys are `schema_version` (integer `1`),
`workspace_root` (absolute existing directory), and `ty_executable` (absolute
path to a preinstalled executable).

| Optional setting | Default or effect |
| --- | --- |
| `request_timeout_seconds` | 20 seconds |
| `initialize_timeout_seconds` | 20 seconds |
| `shutdown_timeout_seconds` | 3 seconds |
| `kill_timeout_seconds` | 2 seconds |
| `mutations` | Disabled, with an empty list of writable roots |
| `state_directory` | Required outside source when writes are enabled |
| `exclusions` | Empty list of literal workspace-relative path prefixes |
| `project_config_files` | `pyproject.toml` and `ty.toml` |
| `limits` | Optional overrides for the documented positive integer limits |

Use saved regular UTF-8 files inside the modeled workspace. Unknown keys and
invalid paths fail validation. Keep the provisioned dependency environment
stable during a session. ty runs in untrusted mode with uv integration disabled.

For the full settings schema, limits, and path rules, see the
[repository configuration reference](https://github.com/tvproductions/gz-mcp-lsp/blob/bb45ea89a19953ff556edd1b67f37f5218414876/docs/configuration.md).
