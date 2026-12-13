# Mutation and recovery

Start with the default read-only setup. To use guarded writes on a supported
platform, identify the permitted writable roots and a private state directory
outside source. Use a verified durable local filesystem for the writable sources
and state directory. Keep other writers idle during mutation and recovery.

1. Enable mutation authority for the bounded roots in the JSON settings.
2. Set Codex's native approval policy for rename and edit and restart the adapter.
3. Request a preview and review the exact diffs, paths, hashes, and expiry.
4. Apply the reviewed plan through the host approval prompt. Keep the receipt.

Preview and apply both require mutation authority. A plan ID identifies the
reviewed bytes. The host approval prompt is the operator's consent boundary.
If a plan expires or goes stale, review a newly generated preview. Retrying the
same committed plan returns its retained receipt rather than applying it again.

A write-enabled startup checks pending transactions before permitting further
writes. Recovery is bounded and can stop on conflicting external changes.
If a conflict is reported, preserve the source and state directory while you
inspect the receipt. A committed disk receipt still records the write if the
subsequent semantic refresh is unavailable. Recovery across multiple files is
supported within the stated boundary, while portable cross-file atomicity is
outside the contract.

[Configuration](configuration.md) · [Tool reference](tools.md)
