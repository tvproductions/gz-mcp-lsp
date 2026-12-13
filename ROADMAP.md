# Roadmap

## Current direction: pre-1.0 consumability, at least 0.2.0

On November 14 the user requested discussion/evaluation of PyPI publication,
GitHub releases, github.io docs, Read the Docs and repository readiness, with
cognitive qualification left open. The development version should advance to
**at least 0.2.0**; actual package/lock metadata remains **0.1.0** until that work
is implemented. This is not 1.0 and does not select a major release or its PRD.

The [assessment](docs/evidence/2026-11-14-releasability-assessment.md) and
[handoff](docs/handoff.md) record observations and the next design decision.
The recommended work order is authority/version reconciliation, consumer
installation/package polish, user documentation, publication automation, then a
release rehearsal and actual registry-installed Codex checks. These are proposed
readiness items, not completed or implementation-approved features. Pages versus
RTD roles and the docs generator remain undecided. No public publication is
authorized. Version subsequent completed backlog items appropriately rather than
holding all work at one unpublished target.

`gz-mindload` 0.1.1 passed independent qualification. The remediation reduced the
number of functions above the cognitive ceiling from 19 to zero. Final engineering
acceptance reconciliation and T13 remain open, and readiness work continues.
See the [cognitive measurement receipt](docs/evidence/2026-12-06-cognitive-baseline.md).
No new runtime capability, hosted runtime or second server is selected. The
starter's shared policy correction is being handled independently upstream.

The December dependency refreshes and GZ Lite updates maintain the existing
nine-tool scope and public contracts. On December 7, GitHub had no product tags
or releases, and PyPI had no product record. Package, runtime and lock metadata
still agree on development version 0.1.0. The consumability requirements above
govern the future target of at least 0.2.0, with strict G5, T13 and release
preparation still open.
See the [December 7 maintenance receipt](docs/evidence/2026-12-07-dependency-update.md).

The December 13 documentation cleanup clarifies product planning authority and
archives inherited starter records. It changes no public contract and adds no
release requirement. GitHub still listed no product tags or releases, and the
PyPI product lookup returned 404. The development version remains 0.1.0 while
the consumability scope and its acceptance gates are pending.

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
