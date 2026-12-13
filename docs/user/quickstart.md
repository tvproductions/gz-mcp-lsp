# Quickstart

This walkthrough uses managed CPython 3.14.10, gz-mcp-lsp 0.2.0, and ty 1.2.0.
Install both executables before starting Codex. The examples use POSIX paths.
On Windows, the equivalents are `Scripts/python.exe`, `Scripts/gz-mcp-lsp.exe`,
and `Scripts/ty.exe` inside their respective environments.

## Install the adapter and ty

Replace `/absolute/path/to` with a directory you control. Run the PyPI install
when that version is available. For a local candidate rehearsal, pass the exact
wheel path instead of `gz-mcp-lsp==0.2.0` to the first `uv pip install` command.

```bash
uv venv --managed-python --python 3.14.10 /absolute/path/to/adapter-env
uv pip install --python /absolute/path/to/adapter-env/bin/python 'gz-mcp-lsp==0.2.0'
uv venv --managed-python --python 3.14.10 /absolute/path/to/ty-env
uv pip install --python /absolute/path/to/ty-env/bin/python 'ty==1.2.0'
```

## Configure a read-only workspace

Save `settings.json` with the absolute workspace and executable paths. The
default settings disable mutations. Paths can contain spaces. In JSON on
Windows, use escaped backslashes or forward slashes.

```json
{
  "schema_version": 1,
  "workspace_root": "/absolute/path/to/synthetic workspace",
  "ty_executable": "/absolute/path/to/ty-env/bin/ty"
}
```

Add the adapter to the trusted project's native Codex `.codex/config.toml`.
Use the absolute path to `settings.json` and the installed `gz-mcp-lsp`
executable. Start a fresh Codex session after saving the configuration.

```toml
[mcp_servers.gz_mcp_lsp]
command = "/absolute/path/to/adapter-env/bin/gz-mcp-lsp"
args = ["--config", "/absolute/path/to/settings.json"]
startup_timeout_sec = 30
tool_timeout_sec = 60
```

## Ask for a definition

Use two files in a disposable workspace. Create `shared.py` with this function.

```python
def run_shared_cli(value: int) -> int:
    return value + 1
```

Create `consumer.py` with this call.

```python
from shared import run_shared_cli

result = run_shared_cli(3)
```

Ask Codex to use the `gz-mcp-lsp` definition tool for `run_shared_cli` in
`consumer.py` at line 2, character 9, using zero-based coordinates and the
absolute file URI. The result should point to `shared.py` at identifier start
line 0, character 4, and return the function declaration. The reviewed local
wheel exercised the same query in the repository's public multi-package fixture.

[Project repository and issue tracker](https://github.com/tvproductions/gz-mcp-lsp)
