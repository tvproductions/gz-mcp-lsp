# Troubleshooting and support

- **Adapter fails to start.** Check that Codex's command and config argument
  are absolute paths and that `ty_executable` points to an existing executable.
  Use a compatible Python installation and a separately provisioned ty.
- **Definition or references are empty.** Save the file and check the local file
  URI and zero-based UTF-16 position. An empty result can mean the server found
  no match. Review diagnostics for unresolved imports or configuration errors.
- **A mutation is disabled or unsupported.** Review the operator settings and
  supported platform. Keep host approval enabled for guarded changes.
- **A preview is stale.** Preview again against current saved bytes and inspect
  the new diff before approving it.
- **Recovery reports a conflict.** Preserve the reported workspace and state
  directory while checking the receipt and reviewing the recovery guidance.

Report a reproducible issue with the adapter, ty and Codex versions, platform,
and a minimal public fixture. Share only sanitized tools and logs. Report
suspected vulnerabilities through the project's security policy.

[Issue tracker](https://github.com/tvproductions/gz-mcp-lsp/issues) ·
[Security policy](https://github.com/tvproductions/gz-mcp-lsp/security/policy) ·
[Mutation and recovery](recovery.md)
