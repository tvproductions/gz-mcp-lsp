# Roadmap

## Proposed first release — 0.2.0

On November 14 the maintainer requested readiness work for PyPI, GitHub Releases,
GitHub Pages and Read the Docs, with a target of at least 0.2.0. On December 13
the maintainer accepted GitHub Pages for discovery and quickstart and Read the Docs
for the canonical versioned manual and approved the written design for
implementation planning. The [release-readiness design](docs/superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md)
records the requirements and ordered backlog. The [implementation plan](docs/superpowers/plans/2026-12-13-pre-1.0-release-readiness.md)
tracks implementation and qualification. The maintainer authorized integrating
the release work and GZ Lite refresh through one PR, followed by a read-only
artifact rehearsal on the merged commit. The [release candidate handoff](docs/handoffs/2026-12-13-release-candidate.md)
records the next acceptance checks.

- **Published baseline and target.** First release proposed at `0.2.0`. On
  December 13, GitHub listed zero product releases or tags and PyPI returned
  HTTP 404. The new package and documentation delivery requirements meet the
  pre-1.0 minor target. Package, lock, MCP and LSP metadata agree on the unpublished
  development version `0.2.0`. The unreleased changelog records the advance.
- **Included and completed.** T0–T11 implemented the nine-tool adapter. Outside-checkout
  builds, installed behavior, native-host receipts and the qualified cognitive check
  establish the development baseline. Consumer packaging and onboarding (R1) and
  documentation builds (R2) passed their branch checks. The candidate and promotion
  workflows are implemented.
- **Candidate qualification.** The R3 artifact rehearsal, exact-commit hosted
  checks, exact-artifact Codex checks, and strict G5 passed for `f1cc226`.
  The maintainer accepted that exact commit for T13.
  [Qualification evidence](docs/evidence/2026-12-13-release-qualification.md)
- **Remaining delivery.** The protected GitHub ref and deployment environments
  are configured. GitHub Pages is enabled with a manual workflow for the
  accepted tag. Complete PyPI publisher registration and Read the Docs project
  setup, then promote the reviewed artifacts and verify a clean PyPI install
  with separately provisioned ty and a Codex query using the published quickstart.
- **Compatibility and exclusions.** Preserve all nine tool contracts, runtime
  settings, mutation safeguards and platform boundaries. Extra tools, a hosted
  runtime, another language server, Backplane adoption, custom domains and
  nonessential CLI enhancements belong outside this release.
- **Publication.** The maintainer authorized publication of the accepted
  `f1cc226` artifact set. The release remains unpublished while delivery
  prerequisites are verified.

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
import check passed. The local Codex query verifies onboarding. Full candidate
H1–H3, strict G5, T13 and published consumer verification remain pending.

### Documentation build proof

The locked MkDocs 1.6.1 builds passed in strict mode on managed Python 3.14.10.
A loopback check loaded the shared quickstart and its CSS under both the Pages
project prefix and a tagged manual prefix. The manual contains the nine-tool
reference and the Pages preview links to the matching manual version. Hosted
builds and public availability remain release-channel checks.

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
with read permissions. Hosted runs and publisher configuration remain pending.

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
uses the 0.2.0 metadata and requires its own verification.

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

Cognitive qualification and gz-skills reconciliation remain named acceptance work,
not waived or indefinitely removed. No release,
second language server or further framework expansion follows from this roadmap.
