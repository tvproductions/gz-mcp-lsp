# Mutation and recovery

Start with the default read-only setup. To use guarded writes on a supported
platform, identify the permitted writable roots and a private state directory
outside source. Use a verified durable local filesystem for the writable sources
and state directory. Keep other writers idle during mutation and recovery.

1. Enable mutation authority for the bounded roots in the JSON settings.
2. Set Codex's native approval policy for rename and edit and restart the adapter.
3. Request a preview and review the exact diffs, paths, hashes, and expiry.
4. Apply the reviewed plan through the host approval prompt using the tool
   that created it. Keep the plan ID and receipt.

Preview and apply both require mutation authority. A plan ID identifies the
reviewed bytes. The host approval prompt is the operator's consent boundary.
If a plan expires or goes stale, review a newly generated preview. A same-tool
retry of a committed plan returns its retained receipt without writing again.
Either authorized mutation tool can retrieve a verified legacy receipt that
predates tool binding.

## Read the apply receipt

An apply response with `isError: false` delivers an outcome record. Read
`result.status` to determine what happened to the source.

| Receipt status | Caller action |
| --- | --- |
| `committed` | The reviewed bytes reached disk. Keep the receipt. If `semantic_state` is `unavailable`, restore a healthy semantic session before relying on semantic results. The disk commit still stands. |
| `no_op` | The plan required no source changes. Keep the receipt. |
| `rolled_back` | The adapter verified the original bytes for every target. Inspect the receipt to see which files were restored, then resolve the cause before reviewing a fresh preview. |
| `recovery_required` | Stop new mutation attempts. Preserve source and the private state directory for operator recovery. |

`semantic_state: "invalidated"` means the next admitted semantic operation must
reconcile the workspace. `semantic_state: "unchanged"` on receipt lookup describes
the lookup itself. It makes no claim about the current source or session health.

## Resolve an interrupted apply

If apply times out, is cancelled, or loses its connection after admission,
the disk outcome may already be committed. Re-establish the same workspace
and private state with mutation authority and use the original tool and plan ID
under the host's approval policy to retrieve a retained outcome. A retained
receipt is returned without writing again. The same apply request can execute
a live preview if the first request never committed and left no receipt. Send
it only if the operator still authorizes that exact reviewed write. If the
prior outcome remains uncertain, preserve the state for operator recovery
before creating a new preview or making further changes.

A write-enabled startup checks pending transactions before admitting further
writes. Recovery can stop if external changes conflict with the journal.
Independent processes can observe intermediate states during a multi-file write.

[Configuration](configuration.md) · [Tool reference](tools.md)
