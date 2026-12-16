# Installed contract handoff — December 16, 2026

## Resume with 1.0-06

Use `implementation/1.0-stable-contract`. The next [roadmap turn](../../ROADMAP.md#stabilize-the-installed-interface)
covers installed launch, settings and catalog behavior. Continue the selected
Superpowers subagent workflow with a fresh implementer and independent review.
Read [Task 1](../superpowers/plans/2026-12-16-stable-contract.md#task-1--installed-contract-10-04-through-10-07-v1v2)
and the [approved settings and platform contract](../requirements/1.0/public-contract.md#installed-profile-and-settings).

1. Inspect [configuration tests](../../tests/test_config.py) and the
   [installed fixture](../../tests/integration/test_installed_server.py).
   Identify missing checks before changing runtime behavior. Run
   `uv run --locked python -m unittest tests.test_config tests.integration.test_installed_server -v`.
2. Verify the outside-checkout CLI, all nine names and annotations, settings
   defaults, malformed keys and types, missing ty executable, paths containing
   spaces, disabled mutations and matching structured and JSON text results.
   Persist the 1.0-04 probe by replacing each required preview or apply field
   with null, one at a time. With mutations enabled on a supported disposable
   workspace, expect 12 INVALID_INPUT responses and unchanged source.
3. Close the turn with reviewed tests and evidence. Continue with `1.0-07`
   for domain errors and receipt responses. The [matrix](../requirements/1.0/traceability.md)
   and [gap assessment](../requirements/1.0/evidence-gaps.md) distinguish
   development evidence from the required exact-candidate runs.

## Save point and authority

At 10:52 UTC the implementation worktree was clean at
`c9c2c01f579008717908dfb4a65ca2f84a358502`, five commits beyond
`origin/main` at `a64f9edc980032f4546f3cc99329a292c68203cc`. The remote
implementation branch did not yet exist. GitHub listed no open issues or PRs.
The original main checkout has uncommitted planning and version changes.
Preserve them. Resume from the implementation branch, where the approved
plan is tracked. Local ignored subagent reports need not be present elsewhere.

The [formal decision](../requirements/1.0/maintainer-review.md#formal-approval)
and plan were recorded in `03b7dcb`. The maintainer retained one pending
major target, **0.2.4 → 1.0.0**, across the approved work. Published
`v0.2.4` points to `b959bbec2f81b5ce146234fb4f8d3436331cb07d`.
Package, lock, MCP and LSP versions agree on 1.0.0. Preserve documented
0.2.4 workflows and safe recovery. No intermediate release is selected.

[Development checks](../handoff.md#implementation-evidence) cover the
disjoint mutation schemas (`5fc4217`) and additive rename preview version
(`fa3a405`). The clean local gate passed with managed CPython 3.14.11 and
uv 0.13.16 after an earlier concurrent staging change interrupted a hook run.
For this save, verify the pushed SHA in both product and documentation CI.
Native qualification, write authority and upgrade verification remain open.
Keep starter maintenance and Backplane separate. Candidate acceptance and
publication each require express authorization.
