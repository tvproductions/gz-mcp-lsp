# Roadmap

## Patch release — 0.2.3

The published baseline is [0.2.2](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.2),
tagged at `091dae070de3152e69d07b8bfa7d53a44ed0c274`. The patch addresses
[GZ Lite verifier compatibility](https://github.com/tvproductions/gzlite/issues/30)
and applies the adopted [ty enforcement policy](https://github.com/tvproductions/gzlite/blob/8a7790edbf4817882c60cf27e09591d3f33e50b5/docs/engineering/python.md#ty-enforcement).
The scope covers development tooling and compatible typing repairs. The nine tools,
settings and saved recovery formats retain their existing contracts.

- **Completed.** The existing hook runs strict ty 1.4.0 across `src`, `tests`,
  and `tools` with zero diagnostics. Removing the isolated semantic fixture's
  empty tool table cleared the verifier's configuration check. Two inherited
  policy links now point to their original targets.
- **Local acceptance.** The four-hook gate ran 202 tests with one platform
  skip. The sdist, wheel, isolated install, 29 engineering tests, import
  contracts, C901, Lizard, and qualified cognitive checks passed. The local
  adapter recovered both an interrupted replacement and a committed decision
  produced by 0.2.2, preserving the expected bytes and modes.
- **Optional verifier.** GZ Lite 0.22.0 stops on the historical starter README.
  A disposable copy with the ten archived Markdown documents reduced to
  headings passed the link check and reached a second blocker. The verifier
  requires its own exact unittest hook. This adopter uses the project's
  existing direct unittest hook. Archive and hook compatibility require
  upstream support.
- **Final qualification.** Annotated tag `v0.2.3` resolves to
  `567c75f742d86ad39da6cd4633eeaf6d2fa8e215`. Product CI passed on Linux,
  macOS, and Windows. Docs CI and the retained artifact rehearsal also passed.
  The exact hosted wheel passed seven native Codex read calls, disabled and
  declined write controls, approved rename and edit, and four process-cleanup
  scenarios. The reviewed manifest SHA-256 is
  `f2d2b55febea90614c48c05e2a82a4a0341b4cfd420674a53689713316b88da6`.
  [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146565306)
  · [Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146565360)
  · [Candidate artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146565329/artifacts/16690077025)
- **Public delivery.** The maintainer authorized publication on December 13,
  2026. GitHub and PyPI served byte-for-byte copies of the reviewed artifacts.
  A fresh PyPI install completed the documented Codex definition query with
  the exact URI, identifier start and complete declaration. The Pages quickstart
  links to the tagged manual. The tagged, stable and latest manuals serve 0.2.3.
  [Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146831774)
  · [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.3)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.3/)
  · [Pages deployment](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146850569)
  · [Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36616254/)
  · [Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36616253/)
  · [Latest preview build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36616319/)
- **Version and scope.** Package, lock, MCP and LSP metadata agree on `0.2.3`.
  New capabilities, native plugin changes, and starter version advancement
  were outside this patch.

## Patch release — 0.2.2

The prior published baseline was `0.2.1`, annotated tag `v0.2.1` at
`ebb2c3274c6420bff39cef48fe9c314582bc8714`. The patch corrects the
[active engineering guide](AGENTS-gzlite.MD), which cited missing or older
local copies of starter policies, and restores the
[documented mutation recovery guarantee](docs/configuration.md#mutation-requests)
when a crash interrupts receipt or lockout recording or when persisting the
commit decision fails. The guide ships in the source archive.

- **Scope.** Resolve the guide's starter policy references at the GZ Lite
  revision in `.gzlite/bundle.lock.json`. Preserve durable rollback outcomes
  across restarts and distinguish commit journal failures from post-commit
  receipt failures using the existing journal and receipt formats. Keep the
  existing product policies, dependency pins and public contracts.
  [GZ Lite #30](https://github.com/tvproductions/gzlite/issues/30) tracks optional
  verifier compatibility. Strict ty profile adoption remains separate.
- **Local acceptance.** All 42 policy links resolve, and the source archive
  contains the repaired guide. The three crash cases reproduced before the fix
  and passed afterward. Both journal failure cases reproduced before the fix
  and passed afterward, and the receipt-only control passed. All four hooks
  passed, with 202 tests and one platform skip in the unittest hook. The build,
  isolated wheel installation, C901, Lizard and qualified cognitive checks
  passed with managed Python 3.14.11 and uv 0.13.15.
- **Final qualification.** Annotated tag `v0.2.2` points to
  `091dae070de3152e69d07b8bfa7d53a44ed0c274`. The three-platform product CI,
  docs CI and artifact rehearsal passed for this commit. The exact hosted
  wheel passed the native Codex read, approved and declined mutation, and
  shutdown probes. All four import contracts and 29 engineering utility
  tests passed. The accepted manifest SHA-256 was
  `3a2243ced3caedc2a4c9dffbbe9a6f3c8ad9457e8e99488bb31c8b46201af33f`.
  [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142553129)
  · [Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142553193)
  · [Candidate artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142575489/artifacts/16688212171)
- **Published delivery.** The maintainer authorized integration and
  publication on December 13, 2026. The GitHub and PyPI downloads matched
  the qualified files byte for byte. A fresh PyPI install passed the Codex
  definition query with the exact URI, identifier start and full declaration.
  GitHub Pages and the tagged and stable manuals serve 0.2.2. The Read the Docs
  `latest` preview was rebuilt from `main` at `1373e70` and its public quickstart
  also installs 0.2.2.
  [Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142856174)
  · [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.2)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.2/)
  · [Pages run](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49143059441)
  · [Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36615672/)
  · [Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36615671/)
  · [Latest preview build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36615778/)

## Patch release — 0.2.1

The patch starts from `0.2.0`, annotated tag `v0.2.0` at
`f1cc226d78d672c5bc79cb2e5484e7a8add0a63f`. The PyPI project description
embedded in that release still calls it an unpublished candidate. This patch
corrects the published install instructions under
[R1 and R5](docs/superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md#requirements-and-backlog).
PyPI populates a version's description on its first upload.
[PyPI upload documentation](https://docs.pypi.org/api/upload/)

- **Scope.** Package the corrected README, align package, lock, MCP and LSP
  version mirrors, and point the release quickstart to the patch. Runtime
  behavior, configuration, and dependency pins retain 0.2.0 compatibility.
  New capabilities and dependency upgrades are outside this patch.
- **Acceptance.** Inspect the wheel and sdist description metadata and verify
  they contain the public install instructions. Run the repository gate and
  strict docs builds. Qualify the retained artifacts from the exact candidate,
  verify hosted CI, then check the public package description, download
  digests, registry-installed Codex query and matching docs after publication.
- **Published.** Annotated tag `v0.2.1` points to
  `ebb2c3274c6420bff39cef48fe9c314582bc8714`. Product and documentation CI
  passed for that commit. The retained wheel and source archive both contain
  the corrected README. The installed wheel passed the Codex quickstart, and
  comparison to 0.2.0 found two runtime version literals as the only changes in
  the installed package sources. The dependency lock changed the project
  version alone.
  [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135785799)
  · [Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135785750)
  · [Candidate rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135785331)
- **Public delivery.** GitHub and PyPI downloads matched the qualified files.
  The public PyPI project page and API show the corrected description.
  A fresh PyPI install on macOS arm64 passed the Codex definition query with
  CPython 3.14.11, Codex CLI 0.177.4 and separately provisioned ty 1.4.0. It
  resolved the exact `shared.py` URI, identifier start 0:4 and full declaration.
  Pages deployment 8515849478 serves the patch quickstart, and Read the Docs
  builds 36614666 and 36614665 serve the tagged and stable manuals.
  [Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135988414)
  · [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.1)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.1/)
  · [Pages quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/)
  · [Tagged manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.1/)
  · [Stable manual](https://gz-mcp-lsp.readthedocs.io/en/stable/)

## Released — 0.2.0

On November 14 the maintainer requested readiness work for PyPI, GitHub Releases,
GitHub Pages and Read the Docs, with a target of at least 0.2.0. On December 13
the maintainer accepted GitHub Pages for discovery and quickstart and Read the Docs
for the canonical versioned manual and approved the written design for
implementation planning. The [release-readiness design](docs/superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md)
records the requirements and ordered backlog. The [implementation plan](docs/superpowers/plans/2026-12-13-pre-1.0-release-readiness.md)
tracks implementation and qualification. The maintainer authorized integrating
the release work and GZ Lite refresh through one PR, followed by a read-only
artifact rehearsal on the merged commit. The [release candidate handoff](docs/handoffs/2026-12-13-release-candidate.md)
records the preparation and closeout.

- **Published baseline and version.** The prior published baseline was empty.
  The new package and documentation delivery requirements set the pre-1.0
  minor target at `0.2.0`. Package, lock, MCP and LSP metadata agree with the
  published version and [changelog](CHANGELOG.md#020--2026-12-13).
- **Included and completed.** T0–T11 implemented the nine-tool adapter. Outside-checkout
  builds, installed behavior, native-host receipts and the qualified cognitive check
  establish the development baseline. Consumer packaging and onboarding (R1) and
  documentation builds (R2) passed their branch checks. The candidate and promotion
  workflows are implemented.
- **Candidate qualification.** The R3 artifact rehearsal, exact-commit hosted
  checks, exact-artifact Codex checks, and strict G5 passed for `f1cc226`.
  The maintainer accepted that exact commit for T13.
  [Qualification evidence](docs/evidence/2026-12-13-release-qualification.md)
- **Delivery acceptance.** Both registries serve the reviewed files. The Pages
  quickstart, tagged manual and stable manual are live. A fresh PyPI install
  with separately provisioned ty passed the published Codex definition query.
- **Compatibility and exclusions.** Preserve all nine tool contracts, runtime
  settings, mutation safeguards and platform boundaries. Extra tools, a hosted
  runtime, another language server, Backplane adoption, custom domains and
  nonessential CLI enhancements belong outside this release.
- **Publication.** The maintainer authorized publication of the accepted
  `f1cc226` artifact set. Annotated tag `v0.2.0` and the first public release
  went live on December 13, 2026.
  [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.0)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.0/)
  · [Pages quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/)
  · [Versioned manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.0/)

`gz-mindload` 0.1.1 passed independent qualification. The remediation reduced the
number of functions above the cognitive ceiling from 19 to zero.
See the [cognitive measurement receipt](docs/evidence/2026-12-06-cognitive-baseline.md).

The [December 7 dependency maintenance](docs/evidence/2026-12-07-dependency-update.md)
and [December 13 refresh](docs/evidence/2026-12-13-dependency-update.md)
retain the same nine-tool scope. The December 13 documentation cleanup
clarifies product planning authority and archives inherited starter records.

### Local 0.2.0 onboarding proof

A wheel installed outside the checkout in a fresh managed Python 3.14.10
environment passed a read-only native Codex CLI 0.177.4 query with ty 1.2.0
(`540d14e83`) on macOS arm64. The public synthetic workspace path contained a
space. Codex called `definition` once at `package_a/__init__.py` position 2:9
and returned `run_shared_cli` with the full expected declaration and identifier
start 0:4 in `shared_runtime/__init__.py`. A separate handshake with the same
installed wheel reported MCP server and LSP client version `0.2.0`.

The source archive guard regression failed before the fix and passed with the
CLI source requirement. The routine hooks, sdist-to-wheel build and isolated
import check passed. The local Codex query verified onboarding before the
candidate and public install checks recorded above.

### Documentation build proof

The locked MkDocs 1.6.1 builds passed in strict mode on managed Python 3.14.10.
A loopback check loaded the shared quickstart and its CSS under both the Pages
project prefix and a tagged manual prefix. The manual contains the nine-tool
reference and the Pages preview links to the matching manual version. The
release delivery checks verified both public hosts.

### Release workflow preparation

The maintainer approved [ADR-0001 edition 001](docs/decisions/ADR-0001-001-release-artifact-provenance.md)
for one verified artifact set. The branch has a read-only candidate workflow
and a separate promotion workflow. Promotion checks the candidate run, exact
commit CI, annotated tag, approved manifest and file digests before either
channel can upload. Each publishing job uses its own protected environment.

Actionlint 1.7.12 and seven offline manifest tests passed. The tests cover the
unchanged artifact set, commit and tag mismatches, a substituted manifest,
changed or extra files, and partial publication with matching or conflicting
digests. The local review corrected artifact staging, protected-branch and exact
push-CI checks, and recovery of a matching interrupted draft. An offline GitHub
rehearsal resumed the same draft ID and refused a conflicting digest before an
upload. The hosted candidate workflow downloads and verifies its own handoff
with read permissions. The delivery checks above verified hosted promotion.

### December 13 GZ Lite refresh

Applied the approved fingerprint
`ced5f9ee7b7f63b97c08695b02a42ff5eec8949d72bce0943d3b22596f919b8b`
from GZ Lite v0.19.0 to [v0.22.0](https://github.com/tvproductions/gzlite/releases/tag/v0.22.0)
at `8a7790edbf4817882c60cf27e09591d3f33e50b5`. The starter reported `configured`
with no pending managed files. The prior lock is archived byte for byte under
`.gzlite/migrated/freshen-300fdf596d91/`. The rollback revision is
`bb45ea89a19953ff556edd1b67f37f5218414876`.

Guarded preparation with Codex CLI 0.177.4 verified `gzlite-0-22-0` at the
project root and a nested directory. Fresh processes loaded GZ Lite v0.22.0,
Superpowers v7.1.0 and gz-skills v0.16.0 from the selected marketplace. The
outside-project discovery control and the user-wide config matched their
baselines. The project retains the lite lane and disabled Backplane v0.4.0.

The standalone refresh passed the local four-hook gate, sdist-to-wheel build,
and isolated distribution check with managed CPython 3.14.10 and uv 0.13.15 at
development version 0.1.0. That checkpoint included 189 tests with one platform
skip and 29 separately run engineering utility tests. The combined candidate
uses the 0.2.0 metadata and passed its own verification.

## Historical initial development scope: 0.1.0

The following retains the earlier first-release decision; the direction above
supersedes its version target and cognitive-only continuation boundary.

On November 11, GitHub lists no published releases and Git has no tags. The
pending first-release target remains **0.1.0**, matching package metadata and
runtime output. Its governing scope is the approved
[reference-parity specification](docs/superpowers/specs/2026-10-28-semantic-navigation-design.md)
and [T0–T13 plan](docs/superpowers/plans/2026-10-28-reference-parity.md).
The original finite outcome is nine accepted tools, bounded mutation safety, installed
Codex interoperability, engineering acceptance and a deliberate stop.

T0–T11 implementation and historical host proof are included completed work;
the November 11 dependency/template reconciliation and November 13 dependency
refresh maintain that same scope.
T12 engineering measurements and changed-input native proof are recorded in the
[November 11 receipt](docs/evidence/2026-11-11-engineering-acceptance.md). Required
qualified cognitive closure was still open at that checkpoint. T13 final review
and acceptance remain included unfinished work. Hosted infrastructure, another language server, generic
LSP expansion and Backplane activation are excluded from this release.

This maintenance adds no product capability or public schema change and does
not select a new major or require its PRD. The first stable 1.0.0 will require a
new PRD. Preserve all existing acceptance gates; no release publication is authorized.

## Implementation sequence

1. Approved 2026-11-01: revision-2 parity/safety specification and implementation plan.
2. After approval, close runtime-input prerequisites and prove MCP–LSP interoperability.
3. Deliver all six reference capabilities with exact targeting and safe write behavior.
4. Accept document/workspace symbols and implementations through pinned ty.
5. Prove actual installed Codex operation, regression behavior and engineering gates.
6. Record full accepted milestone and deliberately stop.

Cognitive qualification and gz-skills reconciliation passed for the released
milestone. A second language server and further framework expansion remain
outside the approved scope.
