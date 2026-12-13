# Supported platforms

| Platform | Read tools | Guarded source changes |
| --- | --- | --- |
| Linux x86_64 | Supported | Supported once operator authority and recovery settings are enabled |
| macOS arm64 | Supported | Supported once operator authority and recovery settings are enabled |
| Windows AMD64 | Supported | Unsupported by the native Windows adapter |

The product targets Python 3.14 and uses one preinstalled ty process for one
workspace. Use finite local workspace paths and keep ty and the adapter
provisioned separately. The native transport is stdio.

A Windows Codex host can use a Linux adapter launched inside WSL. The paths in
the adapter's JSON settings then belong to Linux. See the
[WSL registration example](https://github.com/tvproductions/gz-mcp-lsp/blob/bb45ea89a19953ff556edd1b67f37f5218414876/docs/examples/codex-wsl.toml).
