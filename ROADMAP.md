# Roadmap

## Proposed first release — 0.2.0

On November 14 the maintainer requested readiness work for PyPI, GitHub Releases,
GitHub Pages and Read the Docs, with a target of at least 0.2.0. On December 13
the maintainer accepted GitHub Pages for discovery and quickstart and Read the Docs
for the canonical versioned manual and approved the written design for
implementation planning. The [release-readiness design](docs/superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md)
records the requirements and ordered backlog. The [implementation plan](docs/superpowers/plans/2026-12-13-pre-1.0-release-readiness.md)
awaits review. The [assessment](docs/evidence/2026-11-14-releasability-assessment.md)
and [handoff](docs/handoff.md) retain the earlier discussion.

- **Published baseline and target.** First release proposed at `0.2.0`. On
  December 13, GitHub listed zero product releases or tags and PyPI returned
  HTTP 404. The new package and documentation delivery requirements meet the
  pre-1.0 minor target. Package, lock, MCP and LSP metadata agree on development
  version `0.1.0`. Reconcile these mirrors and the changelog in R1 when the
  approved scope reaches its version-change checkpoint.
- **Included and completed.** T0–T11 implemented the nine-tool adapter. Existing
  outside-checkout builds, installed behavior and host receipts establish the
  development baseline. The qualified cognitive check passed.
- **Included and remaining.** R1–R5 cover consumer packaging and setup, the
  quickstart and manual, release preparation, candidate acceptance, and published
  consumer verification. The first-release outcome is a verified install of the
  published package, separate ty provisioning, and an actual Codex query using
  the documented setup. Exact-candidate routine and deeper checks, strict G5,
  T13, and the channel and consumer checks in the design govern acceptance.
- **Compatibility and exclusions.** Preserve all nine tool contracts, runtime
  settings, mutation safeguards and platform boundaries. Extra tools, a hosted
  runtime, another language server, Backplane adoption, custom domains and
  nonessential CLI enhancements belong outside this release.
- **Publication.** Unpublished. Review the implementation plan before execution.
  Publication requires explicit authorization.

`gz-mindload` 0.1.1 passed independent qualification. The remediation reduced the
number of functions above the cognitive ceiling from 19 to zero.
See the [cognitive measurement receipt](docs/evidence/2026-12-06-cognitive-baseline.md).

The [December 7 dependency maintenance](docs/evidence/2026-12-07-dependency-update.md)
retains the same nine-tool scope. The December 13 documentation cleanup
clarifies product planning authority and archives inherited starter records.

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

This is starter maintenance for the existing nine-tool scope. Package, lock,
MCP and LSP metadata agree on development version 0.1.0. The product uses its
own three-platform workflow and four-hook gate. The local gate passed with
managed CPython 3.14.10 and uv 0.13.15, including 189 tests with one platform
skip and an isolated distribution check. The separate engineering suite passed
29 tests. The proposed 0.2.0 scope above governs the remaining acceptance and
consumer delivery work.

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
