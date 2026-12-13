# Handoff — first release candidate

## Resume point

Continue the unpublished `0.2.0` release on `release/pre-1.0`. The implementation
checkpoint was `91f2309388f49d83ff8969240445b88e60b1aaf7` when this handoff was
prepared at 14:40 UTC on December 13, 2026. The handoff save point follows that
commit. Verify the branch tip and the exact push CI for `Check gz-mcp-lsp` and
`Check documentation builds` before relying on hosted results.

The next bounded decision is how to integrate the release branch and the separate
local GZ Lite refresh. After the intended integration is authorized and the
read-only workflow is on the default branch, dispatch it for the exact candidate
SHA. A passing run should build, upload, re-download and verify one manifest,
wheel, and sdist set without publishing. This is Task 3 of the
[implementation plan](../superpowers/plans/2026-12-13-pre-1.0-release-readiness.md#task-3--prepare-and-rehearse-the-artifact-workflow-r3).
[GitHub workflow dispatch rules](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch)

## Saved work

- `5392249` advances the package, lock, MCP and LSP mirrors to `0.2.0`, documents
  the consumer setup, and adds the source archive guard.
- `e7166b1` adds a shared quickstart, the Pages and Read the Docs builds, and
  build-only docs CI. The user approved the Pages quickstart and versioned
  Read the Docs manual. [Release design](../superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md)
- `564b4f5` records the approved artifact architecture and implements candidate
  build and promotion workflows. `91f2309` adds clean staging, read-only hosted
  handoff verification, protected default ref and push-CI checks, and resumption
  of a matching GitHub draft by release ID.
  [Approved ADR-0001](../decisions/ADR-0001-001-release-artifact-provenance.md)

The project keeps the nine-tool contract and the lite lane. The release branch
starts from the committed GZ Lite v0.19.0 configuration. The separate primary
`main` checkout has an approved v0.22.0 refresh in its working tree. Preserve
that change when choosing the combined candidate. Its native discovery evidence
applies to that checkout. Backplane remains disabled.

GitHub listed no product tags, releases, or open issues on December 13. The
prior PyPI lookup returned 404. The approved target covers consumer packaging,
user docs, artifact delivery, and published-install verification. Package,
lock and both protocol mirrors agree on `0.2.0`. The branch save is authorized.
Integration, service setup, deployment, tagging and publication require their
own authorization. [Release scope](../../ROADMAP.md)

## Local evidence and remaining checks

The first hosted docs run built both sites and then failed because the runner
lacked ripgrep. The follow-up workflow uses standard grep for the same navigation
checks. Verify both workflows for the latest push.
[Initial docs run](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49123173056)

- Managed CPython 3.14.10 and uv 0.13.15 on macOS arm64 passed the routine hooks,
  the sdist-to-wheel build, and isolated distribution verification. The routine
  suite ran 197 tests with one platform skip. Both MkDocs 1.6.1 builds passed in
  strict mode, and loopback checks loaded the quickstart and local styles under
  each deployment prefix.
- Actionlint 1.7.12 and seven manifest tests passed. The offline draft rehearsal
  reproduced the old conflict, resumed a matching draft by ID, and rejected a
  conflicting digest before uploads. At `91f2309`, the local manifest SHA-256
  was `9daaba1a2c64b385434ef75dcc9baa0627e1d26df5289a474d61d484125024f6`.
  Rebuild and verify a new manifest for a different source commit. The binaries
  and full logs are local-only.
- Actual Codex CLI 0.177.4 with ty 1.2.0 passed seven semantic reads against the
  installed wheel and resolved the literal two-file quickstart. The wheel
  SHA-256 was `e03c218cdf7bb16861ff5c497b3c47f65c4de5d1357c51a995b607ac030568bf`
  at `91f2309`. Exec mode stopped both mutation previews before product delivery.
  Still exercise native approved and denied mutations and verify failure cleanup
  using the selected candidate. [Host acceptance rows](../discovery/acceptance-matrix.md#host-and-engineering-acceptance)
- C901, Lizard, qualified cognitive scoring, import contracts, deptry and 29
  engineering utility tests passed locally. The host-resolved audit reported
  zero affected dependencies among 110 audited selections. Carry forward strict
  G5 and T13 reconciliation with candidate-matched evidence. Publisher ownership,
  protected environments, public docs, and a registry-installed Codex check
  remain open. [Previous project handoff](../handoff.md)

Use one checkpoint per session. Start with branch CI and integration, then
qualify the accepted artifact and native host behavior. Use the project's Git
sync and release workflows at their respective authorization boundaries.
