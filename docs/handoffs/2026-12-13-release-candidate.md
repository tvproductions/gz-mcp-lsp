# Handoff — first release candidate

## Release closeout

The first public release, `v0.2.0`, is tagged at
`f1cc226d78d672c5bc79cb2e5484e7a8add0a63f`. Exact-commit hosted checks,
artifact rehearsal, native H1–H3, quickstart and strict G5 passed. The
[qualification record](../evidence/2026-12-13-release-qualification.md) gives
the retained artifact IDs and digests, T13 review, and delivery results.

The maintainer accepted the milestone, registered the PyPI publisher and
authorized publication. The protected promotion and Pages workflows passed.
GitHub and PyPI downloads matched the qualified artifact files. Both the
tagged and stable manuals are live, and the clean PyPI install passed the
Codex quickstart.
[GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.0)
· [Delivery evidence](../evidence/2026-12-13-release-qualification.md#published-channels-and-registry-install)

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

The project keeps the nine-tool contract and the lite lane. The combined
candidate incorporates the approved GZ Lite v0.22.0 refresh. The [release record](../evidence/2026-12-13-release-qualification.md#december-13-gz-lite-refresh)
records its provenance and the primary checkout's native discovery evidence.
Backplane remains disabled.

Before publication, GitHub listed no product tags or releases, and PyPI
returned 404. The approved target covers consumer packaging, user docs,
artifact delivery, and published-install verification. Package, lock and both
protocol mirrors agree on `0.2.0`.
[Release scope](../evidence/2026-12-13-release-qualification.md#released--020)

## Historical branch evidence

The first hosted docs run built both sites and then failed because the runner
lacked ripgrep. The follow-up release-branch checks passed using standard grep
for the same navigation checks.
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
  The selected candidate subsequently passed native approved and denied mutations
  and failure cleanup. [Host acceptance rows](../discovery/acceptance-matrix.md#host-and-engineering-acceptance)
- C901, Lizard, qualified cognitive scoring, import contracts, deptry and 29
  engineering utility tests passed locally. The host-resolved audit reported
  zero affected dependencies among 110 audited selections. The release
  qualification records the candidate-matched G5 and T13 reconciliation.
  [Previous project handoff](../handoff.md)
