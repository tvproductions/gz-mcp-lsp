# Changelog

## [0.5.0] — 2026-12-19

### Added

- Document the 15 MCP domain errors, contextual retryability, and how to
  interpret cancellation and mutation receipts.

### Changed

- Adopt GZ Lite 0.28.1 for project tooling and retain the full unittest gate.
- Update the packaged installation instructions and public quickstart to 0.5.0.

### Fixed

- Report workspace configuration scan I/O failures as non-retryable
  `WORKSPACE_BUSY`.

## [0.4.0] — 2026-12-19

### Changed

- Apply and receipt lookup for new mutation plans require the tool that created
  the preview. A same-tool retry returns its receipt without writing again.
- Validate saved transaction decisions before receipt lookup or recovery.
  Either authorized mutation tool can retrieve a verified legacy receipt.
- Updated the packaged installation instructions and hosted quickstarts to 0.4.0.

## [0.3.0] — 2026-12-19

### Added

- Rename previews report the document version requested by ty alongside the
  adapter's snapshot version.

### Changed

- The MCP catalog describes the separate preview and apply request schemas
  for `rename_symbol` and `edit_file`.
- Updated the supported quickstart to ty 1.5.0 and the runtime to MCP SDK 2.4.0.
- Adopted GZ Lite 0.27.0 and refreshed dependencies and build tooling.

### Security

- Updated the hygiene dependency urllib3 to 2.8.1 to address four published
  advisories.

## [0.2.4] — 2026-12-14

### Changed

- Updated the project-scoped engineering bundle to GZ Lite 0.23.0 and pinned
  gz-skills 0.16.3 through the project's Codex catalog.
- Updated the packaged installation instructions and public quickstart to 0.2.4.

## 0.2.3 — 2026-12-13

- Enable strict ty checks in the existing hook and resolve typing diagnostics
  across the adapter, tests, and engineering tools.
- Remove an empty tool table from the standalone semantic fixture and repair
  two historical policy links in the product documentation.
- Align the packaged installation instructions and quickstart with 0.2.3.

## 0.2.2 — 2026-12-13

- Preserve completed rollback outcomes across a crash. Rebuild missing receipts
  and restore mutation lockout when the saved outcome requires operator recovery.
- Roll back when the saved journal still shows a commit in progress. Report
  uncertain durability when the final commit journal cannot be synced.
- Point the engineering guide to the exact adopted GZ Lite documents and
  sections so contributors can open the governing policies from a checkout
  or source archive.

## 0.2.1 — 2026-12-13

- Correct the PyPI project description to show installation from PyPI.
  Align the versioned quickstart with the patch release.

## 0.2.0 — 2026-12-13

- Publish the first release on PyPI and GitHub Releases. Deploy the GitHub
  Pages quickstart and the tagged and stable Read the Docs manual.

- Refresh managed CPython to 3.14.11, uv and uv_build to 0.13.15, Ruff to
  0.17.7, ty to 1.4.0, and ten transitive dependencies. Align the CI,
  Read the Docs and quickstart pins with the maintained toolchain.

- Adopt GZ Lite v0.22.0 with project-scoped Codex preparation, Superpowers
  v7.1.0 and gz-skills v0.16.0. The shared handoff workflow now runs Git sync
  by default and accepts `handoff only` for a local save.

- Build the GitHub Pages quickstart and versioned Read the Docs manual from
  shared Markdown. Add a candidate artifact workflow and verify the reviewed
  commit, manifest, and package digests before promotion.

- Align package and protocol versions at 0.2.0 for the first consumer release.
  Document how to install the local candidate and register the default read-only
  adapter with a separately provisioned ty. Add project URLs and verify that
  the source archive retains the CLI source and build and test inputs.

- Clarify the product's planning authorities and archive nine inherited GZ Lite
  handoffs in `docs/provenance/gzlite-handoffs/` with their contents intact.

- Refresh the MCP SDK's transitive dependencies to HTTPX2 and HTTPCore2 2.18.1
  and Uvicorn 0.56.0. Reconcile project-only duplicate plugin settings through
  GZ Lite 0.19.0.

- Pin the qualified gz-mindload scorer in the on-demand hygiene group. Refactor
  declaration extraction, protocol validation, mutation planning and recovery,
  workspace traversal, test peers and archive checks to meet ceiling 15.

- Update ty to 1.2.0, uv and uv_build to 0.13.13, setup-uv to v10.4.2,
  and nine transitive dependencies. Freshen to GZ Lite v0.19.0 and load
  `gzl-update` from its project-pinned marketplace plugin.

- Update ty to 1.0.0, Ruff to 0.17.6, uv and uv_build to 0.13.12, and refresh
  the locked dependency graph and setup-uv pin. Retain Python 3.14.10 and
  select its December 1 managed build with OpenSSL 3.5.10.
- Adopt GZ Lite v0.15.0 with its versioned project marketplace, gz-skills
  v0.15.1, retained Superpowers v7.0.2 and disabled Backplane v0.4.0.

- Clarify existing release planning: PRDs guide majors, selected work and
  requirements drive minors, and fixes drive patches. Require explicit scope,
  version rationale and acceptance evidence; preserve current release gates.

- Preserve the pre-1.0 release-readiness evaluation and new resume point for
  PyPI, GitHub releases, GitHub Pages and Read the Docs. Record the user's
  at-least-0.2.0 direction, current unchanged 0.1.0 metadata, unresolved docs
  choices and cognitive qualification as an open gap; no publication performed.

- Refresh native Codex acceptance on ty 0.0.104 and Codex 0.169.0: all nine
  tools, mutation approval/denial, exact file changes and failure cleanup have
  fresh macOS evidence. Keep cognitive qualification UNKNOWN and G5/T12 incomplete.

- Update ty to 0.0.104 and transitive Grimp to 3.20; verify the installed
  semantic integrations and import-contract controls. Retain Python 3.14.10,
  the existing plugin selections and unresolved G5/T12 qualification.

- Refresh uv/uv_build to 0.13.8, Ruff to 0.17.5, ty to 0.0.103, Coverage to
  7.17.3, complexipy to 9.0.0 and transitive stevedore to 5.10.0. Refresh
  immutable managed-Python build metadata while retaining Python 3.14.10.
  Keep complexipy unqualified and G5/T12 incomplete; no T13 or release.
  Refresh the bounded handoff with the completed upstream starter correction,
  current verification, local provisioning details and exact next resume step.

- Measure T12 engineering acceptance, enforce four reviewed import contracts and
  remove five existing Lizard ceiling violations without changing public behavior.
  Add three result-budget/JSON regressions; bounded product mutation kills 13/13.
  Record current installed Codex read/mutation/approval and process-failure proof,
  coverage and reviewed deeper findings. Keep required cognitive qualification
  UNKNOWN, G5 incomplete and T13 unexecuted; no release or threshold waiver.

- Preserve the post-maintenance handoff with exact-commit three-platform results,
  completed native source reconciliation and concrete T12 entry work. Keep
  remaining engineering/cognitive/native-behavior gaps and the stop before T13.
  Record intermittent local integration timeouts and unchanged focused passes
  without weakening verification deadlines.

- Update the adopted starter to v0.9.0 and independently select Superpowers
  v7.0.2, gz-skills v0.10.1 and disabled Backplane v0.2.0. Reconcile released
  adoption/release-scope policies while preserving the product's uv minimum,
  lite profile, native activation scope and engineering ceilings. Verify cached
  plugin content against complete published source snapshots.
- Refresh uv/uv_build to 0.13.7, Ruff to 0.17.4, ty to 0.0.101, Coverage to
  7.17.2, Import Linter to 2.16, Cosmic Ray to 8.9.0 and Lizard to 1.26.0;
  regenerate the full uv lock. Requalify Lizard's existing counting contract
  without changing thresholds or concealing existing findings. Keep Python
  3.14.10, MCP SDK 2.3.0 and the unpublished product target 0.1.0.
- Restore the normal request budget after the mutation drain-timeout assertion,
  preventing its 50 ms test setting from timing out an unrelated final read.

- Disable the inherited gz-skills marketplace identity only in this project,
  eliminating duplicate skill discovery while preserving global activation.
  Record fresh inside/outside probes and the separate installed-version drift.

- Backport starter v0.9.0's minimum-only uv compatibility policy: accept uv
  >=0.13.6 while retaining tested CI uv 0.13.6. Remove the version-only rejection
  of newer local/Dependabot executables; preserve Python and package/backend pins.
  This belongs to the existing unpublished 0.1.0 scope, not a new release.

- Complete T11 installed nine-tool coverage with shared_runtime/run_shared_cli
  and three importing packages, exact artifact origin and stronger license/resource
  guards. Record actual Codex model-driven reads, native mutation accept/decline,
  unchanged denied hashes and timeout/death/EOF reaping over the Windows-to-Linux
  bridge. Print CI platform skip inventories and add isolated registration examples.
  Preserve programmatic-approval limits and T12/T13 acceptance gaps.

- Implement T10 document_symbols, workspace_symbols and implementations with
  preserved hierarchy/duplicates, honest unresolved ranges, advertised resolution,
  external scope metadata and generation-pinned search/resolve. Add installed
  real-ty hierarchy/override/empty/changed-workspace checks and nine-tool catalog
  assertions. Stop before T11 host acceptance.

- Consolidate both implementation histories on main using the explicitly selected
  verified T9 runtime. Preserve the independent read-first tree, pending planning
  files and execution records; retire the linked worktree after verification.

- Refresh the T9 handoff with its final verified implementation SHA/CI,
  shared mutation-result contract, validation baseline and bounded T10 resume
  checklist. Preserve outstanding acceptance gaps; no T10 implementation.

- Use the common success envelope for both mutation actions; retain preview
  metadata under result with UTF-16, generation and saved-document provenance.

- Implement T9 rename_symbol/edit_file preview/apply tools, production recovery
  admission, immutable retained previews and coordinated disk/semantic outcomes.
  Preserve durable receipts through cancellation and restart; add installed
  actual-ty mutation/recovery tests. Windows writes remain unsupported.

- Implement T8 internal guarded POSIX transactions, exact-byte/mode rollback,
  private durable journals/receipts and conservative crash recovery. Add actual
  process-death tests; Windows writes remain rejected. T9 mutation tools and
  production startup recovery remain pending.

- Canonicalize temporary test roots and bound barrier waits; keep short deadlines
  only in explicit timeout controls. Cap CI jobs so portability failures cannot
  leave the suite waiting indefinitely. Production runtime behavior is unchanged.

- Add the T7 handoff with bounded-session execution, T8 transaction/recovery
  contracts, remaining acceptance gaps and branch synchronization instructions.

- Implement T7 immutable, zero-IO edit plans with original UTF-16 ranges,
  byte-exact after-images, alias/overlap/resource-operation rejection and
  content-bound preview identities. Mutation tools and filesystem writes remain pending.

- Implement T6 current pull diagnostics with saved-identity resultId caching,
  full-list unchanged handling, related-document scope and bounded source context.
  Verify actual installed error/repair/dependency behavior; distinguish every
  replacement transport by generation epoch and reject untracked semantic inputs.

- Implement T5 definition/references and complete authorized declaration source,
  preserving caller UTF-16 positions, distinct ranges and original hover forms.
  Verify three-consumer/decoy, decorated/nested/async/constant and Unicode fixtures
  through direct ty and an installed MCP adapter; enforce aggregate result limits.

- Implement T4 production hover, saved-file generation/read/exclusive leases,
  stale-result rejection, bounded document synchronization and fail-closed ty scope.
  Verify installed hover and local gates on Windows/Linux; actual Codex allows
  hover and denies it without an adapter call. Add three-platform CI lanes;
  macOS/hosted CI and final mutation/host acceptance remain pending.

- Implement T3 one-child ty lifecycle and official SDK stdio CLI, rejecting
  unsolicited edits and unreaped-child replacement. Verify actual ty startup,
  MCP framing/EOF and installed command behavior; semantic catalog awaits T4.

- Implement T2 bounded LSP byte framing, response correlation, callbacks,
  cancellation/deadlines and failure cleanup; add eleven controlled-stream tests.
  Real-server and MCP interoperability remain unaccepted.

- Implement T1 JSON settings, strict coordinates, contained UTF-8 snapshots and
  bounded byte-based workspace manifests; Windows writes remain unsupported.
  Add exact-byte portability regression coverage for subprocess diagnostics.

- Adopt official mcp==2.3.0 for T0; enforce its exact wheel requirement, retain
  distribution leakage guards and verify Python 3.14 SDK schema/results/cancellation.
  Record native plugin scope failure and unresolved cognitive qualification.

- Record approval of the revised plan and linked specification; begin T0 on an
  isolated implementation branch. Runtime acceptance remains evidence-gated.

- Correct second-review plan gaps: wire startup recovery before mutation admission,
  separate workspace generation leases from document snapshots, and place T0's
  failing dependency-policy test before verifier and SDK changes. Planning only.
- Correct four execution details in the unapproved plan: production hover at T4,
  coordinated concurrent reads/restarts/commits, explicit platform verification
  lanes and an early actual Codex feasibility checkpoint. Architecture and scope
  remain unchanged; no runtime task started.
- Reconcile unapproved design/plan prerequisites with ty 0.0.95 and the completed
  gz-skills 0.8.3 update; retain execution-host verification, unresolved cognitive
  qualification and all pending human decisions. No implementation authorized.
- Set the product's initial development version to 0.1.0 at user direction;
  no tag or release publication.
- Update ty to 0.0.95 and six transitive development/hygiene dependencies;
  update the pinned setup-uv action to v10.3.3.
- Independently select gz-skills v0.8.3 and reconcile project catalogs, provenance
  and native marketplace source while retaining starter v0.7.1, lite and disabled
  Backplane. See the [update receipt](docs/evidence/2026-10-31-dependency-update.md).
- Revise the intended objective to six-tool Go reference parity, corrected semantic
  targeting, three bounded ty navigation extensions, actual Codex acceptance and stop.
- Pin source assessment to latest release v0.1.1 and main e4395849, distinguishing
  unchanged implementation from dependency metadata updates and unverified behavior.
- Prepare unapproved write-safety specification, acceptance matrix and phased
  Superpowers implementation plan. No runtime code or dependencies added.

### Initialization

- Initialize gz-mcp-lsp directly from the public skills-first starter template.
- Record adopted v0.7.1 provenance, lite profile, independent product metadata,
  Python baseline, public contribution/security guidance and routine CI.
- Review mcp-language-server v0.1.1 and official MCP/LSP/ty documentation.
- Propose architecture and capability acceptance cases for human review.
- No adapter runtime, accepted semantic capabilities, tag or release.

Starter history remains in the initial generated commit and published starter;
its versions and release receipts do not version or certify this product.

[0.5.0]: https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.5.0
[0.4.0]: https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.4.0
[0.3.0]: https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.3.0
[0.2.4]: https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4
