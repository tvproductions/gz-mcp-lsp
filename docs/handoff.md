# Project handoff

## Resume point

Start `1.0-08` from `main` when the planned 0.6.0 minor is taken up. Confirm
the scope against published 0.5.0 at intake. Establish the comparison between
direct ty and installed MCP results using independent fixture expectations.
The first check must accept a known-good pair and reject the wrong identifier
position, changed span, removed reference, added duplicate and substituted
result. Preserve ranges, duplicate entries, nullable selections, source
provenance and symbol hierarchy. The comparison method supports the seven
read tools and rename preview in `1.0-09` through `1.0-13`.
[Implementation plan](superpowers/plans/2026-12-16-stable-contract.md#task-2--paired-semantic-comparisons-10-08-through-10-13-v2) ·
[Roadmap](../ROADMAP.md#minor-releases-toward-100)

## December 20 0.5.0 save point (UTC)

At 01:32 UTC the worktree was clean on `main`. Local and remote `main` and
`release/0.5.0` matched at `686f9eda0ce4366dc465cac6bd60c449ada99754`.
Three-platform product CI and docs CI passed on both branches. GitHub showed
zero open issues and pull requests.
[Main product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50553809284) ·
[Main docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50553809350) ·
[Release branch product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50553809372) ·
[Release branch docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50553809377)

GitHub and PyPI publish `v0.5.0` from
`3bfda53fcde4456207d1a0e701240ef018f4631b`. Registry byte checks and the
installed Codex smoke passed. GitHub Pages and the tagged and stable Read the
Docs quickstarts serve 0.5.0. The package, lock, MCP and LSP versions agree on
0.5.0. Retain the published wheels and receipt replays for compatibility
checks on later candidates.
[Publication and compatibility evidence](evidence/2026-12-13-release-qualification.md#verified-050-publication)

The verified profile uses managed CPython 3.14.11, uv 0.14.0, ty 1.5.0 and
MCP SDK 2.4.0. GZ Lite 0.28.1 has verified project-scoped Codex discovery
with Backplane disabled. The checked official releases match the selected
starter, companion plugins and tools at this checkpoint.
[Starter and discovery evidence](evidence/2026-12-13-release-qualification.md#gz-lite-0281-maintenance)

## December 19 0.4.0 save point

Observed at 18:59 UTC. The clean `release/0.4.0` checkout, local `main`, and
both remote branches matched at `e54c770bc0303ccc513f8b6f8d94086c61158a93`
before this handoff. Three-platform product CI and docs CI passed on both
branches. GitHub showed zero open issues and pull requests. Package, lock,
MCP and LSP versions agree on 0.4.0. The next minor is still planned.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50521280377) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50521280429)

The `v0.4.0` tag identifies the published source. GitHub and PyPI matched
the accepted artifacts, the registry-installed Codex quickstart passed, and
Pages and both Read the Docs quickstarts serve 0.4.0. Retain the 0.2.4 and
0.3.0 recovery cases for future compatibility checks. Use a separately
installed adapter, a disposable workspace and a project-local MCP
registration for native product qualification.
[Publication record](evidence/2026-12-13-release-qualification.md#verified-040-publication) ·
[Candidate verification](evidence/2026-12-13-release-qualification.md#040-candidate-verification)

## December 19 post-publication save point

Observed at 16:04 UTC. The clean `release/0.3.0` checkout, local `main`,
and both remote branches were at `0ddabf26e74e25475e23616a841972ec08c4646f`
before this handoff. Product CI on Linux, macOS and Windows and docs CI
passed on both branches. GitHub showed zero open issues and pull requests.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50508259113) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50508258931)

GitHub and PyPI publish 0.3.0 from `ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae`.
Both registries served the qualified wheel and sdist byte for byte. The
registry-installed Codex quickstart and the public Pages quickstart passed.
[Publication record](evidence/2026-12-13-release-qualification.md#verified-030-publication)

The next planned minor is 0.4.0 for originating-tool write authority and
legacy receipt recovery. Package, lock, MCP and LSP versions on the release
branch report 0.3.0. The local `implementation/1.0-stable-contract` branch
remains at `03d4241`, two commits ahead of its remote. Its Linux and macOS
development replay covers 0.2.4 receipts and interrupted transactions.
Carry those cases into exact-candidate qualification on both platforms.
The maintenance stash `90b31c4` remains available as historical evidence.
[Roadmap](../ROADMAP.md#minor-releases-toward-100) ·
[Development replay](evidence/2026-12-13-release-qualification.md#december-19-write-authority-development-replay)

## December 19 candidate save point

Observed at 15:28 UTC on `release/0.3.0`. Local HEAD and the remote branch
were both at `ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae` before the handoff
sync. The worktree held the release evidence and handoff edits.
The retained artifact from run `50504572241` expires March 19, 2027.
The resumed review verified the manifest against the candidate commit
and checked both package digests before the maintainer accepted the set.
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50504572241/artifacts/17316451774) ·
[Artifact provenance procedure](decisions/ADR-0001-001-release-artifact-provenance.md)

## December 18 save point

Observed at 23:32 UTC. The clean release branch started this handoff at
`31f04a51c810784460299b5cda27ddc676222024`. Product and docs CI passed on that
checkpoint. GitHub listed zero open issues and PRs. The latest published version
is [0.2.4](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4) at
`b959bbec2f81b5ce146234fb4f8d3436331cb07d`. The pending 0.3.0 minor covers
mutation request schemas and the additive rename preview document version.
[Checkpoint CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50405834669) ·
[Checkpoint docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50405834692)

Use `5927abf283b3976cc5db0322d96208833481cfad` as the artifact source. Its
three-platform CI, docs builds, artifact rehearsal, installed 0.2.4 wheel
comparison and native macOS Codex smoke passed. The artifact set expires
March 18, 2027. The first local hover test timed out and the full gate passed
on retry. The [candidate verification record](evidence/2026-12-13-release-qualification.md#030-candidate-verification)
holds the exact digests and results. Retrieve the reviewed files from the
[retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50403897355/artifacts/17274740302).

The native smoke result comes from an isolated scratch workspace. An earlier
attempt invoked an archived probe, rewrote ignored inventory and log files,
and recopied its synthetic fixture. The archived transcript was restored to
its recorded hash. The other rewritten archive files and the scratch output
are local-only. Use a fresh scratch directory for future smoke runs and keep
the raw files out of the repository.

The 0.2.5 maintenance stash and the local 1.0 write-authority work recorded
below are separate pending work. Their commits and stash are outside this
release handoff's sync scope.

## December 16 save point

Observed at 23:25 UTC before this sync. The release branch was at
`4c32c69d7b1d158d457de900f6ded9fcae85be39` with the revised roadmap in the
worktree. The package, lock, MCP server and LSP client report `0.3.0`.
The local gate, source-independent build, isolated install and both strict
docs builds passed on that revision with managed Python 3.14.11 and
uv 0.13.16. The published baseline is still
[`v0.2.4`](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4)
at `b959bbec2f81b5ce146234fb4f8d3436331cb07d`. The hosted checks for
this handoff establish the branch checkpoint. Exact release qualification
also needs the candidate and product evidence above.

The maintainer selected intermediate minors on the way to the approved
1.0.0. The roadmap records the installed interface, write authority, typed
outcomes, direct ty comparisons, freshness and lifecycle, and native Codex
support as release slices. The active version is 0.3.0. Derive each later
number from the published baseline and complete selected scope at intake.
[Minor release sequence](../ROADMAP.md#minor-releases-toward-100) ·
[1.0 PRD](requirements/1.0/prd.md)

The write-authority implementation is local to the
`implementation/1.0-stable-contract` branch at
`03d4241f1f3f526e5645c0407d007c4256392f24`. Its remote tip was
`f565cf0c1ae62f4e3cfd519d0424f18a2a7189a1` at observation. Local checks and
the macOS 0.2.4 recovery probe passed. Linux and exact-candidate upgrade
qualification are open. The stable branch resumes at `1.0-07`. The
unpublished 0.2.5 starter and dependency changes are saved in the maintenance
stash `90b31c4`. Their release order is undecided.
[Stable implementation plan](superpowers/plans/2026-12-16-stable-contract.md)

## Implementation evidence

**`1.0-06` complete, December 16.** The development wheel, installed outside
the checkout, launched through the `gz-mcp-lsp` console entry point. The
suite checked all nine tool names and annotations, both advertised mutation
branches, canonical paths with spaces, settings defaults, and typed startup
errors for malformed settings and a missing ty executable. It checked
structured and JSON text results, default write disablement, and all 12
required-field null substitutions with writes enabled. All 12 returned
`INVALID_INPUT` and preserved the workspace bytes. A deliberate wrong
expectation failed all 12 assertions. The focused suite passed 12 tests on
macOS arm64 with managed Python 3.14.11, uv 0.13.16, MCP 2.3.0, and ty 1.4.0.
Independent review passed. A startup probe with a shadow package on
`PYTHONPATH` confirmed the probe still used the installed wheel. The local
locked gate passed with 208 tests passing and the Windows-only startup
control skipped. The source-independent build, isolated distribution
verification, both strict documentation builds, and scoped C901, Lizard
and qualified cognitive checks passed. An earlier hook run rejected
concurrent edits and the settled tree passed on rerun. Exact-candidate and
native platform checks remain open. Codex could not load the pinned
GZ Lite marketplace snapshot in this checkout, so native skill discovery
remains unverified.
[Prior checkpoint](handoffs/2026-12-16-installed-contract.md)

**`1.0-05` complete, December 16.** Commit `fa3a405` exposes ty's requested
`document_version` per rename target. Independent review passed. All 27
focused tests and the full local gate passed on the committed revision.
Fixtures covered versions 0 and 7, null, unversioned edits, conflict and the
exact result byte limit. With ty 1.4.0 and an isolated development wheel on
macOS arm64, both targets of a two-file rename reported null as requested
and retained snapshot version 1. Direct edit previews omitted the field.
The preview left the two targets and same-name decoy unchanged.

**`1.0-04` complete, December 16.** Commit `5fc4217` aligned both mutation
catalog schemas with the existing preview and apply guards. Independent review
approved scope and quality. The regression failed on both missing branches
before the change. All 13 focused tests, the four hooks, build and distribution
verification passed on macOS arm64 with managed Python 3.14.11 and uv 0.13.16.
An isolated development wheel rejected all 21 malformed schema fixtures.
Both tools preserved source during preview and applied the expected bytes
in a disposable workspace with spaces. Replacing each required field with null
in turn produced 12 INVALID_INPUT responses and no writes. Add those live null
checks to the persistent installed catalog suite in `1.0-06`. Exact-candidate
qualification remains open.

`1.0-03` is complete. On December 16 the maintainer approved the platform,
reviewer, trial and measurement requirements. Pin exact profiles before
qualification. V3–V6 and V8 remain open for candidate evidence.
[Decision record](requirements/1.0/maintainer-review.md#decisions-for-formal-review)

`1.0-02` is complete. On December 16 the maintainer approved originating-tool
binding for live apply and new receipt lookup, with authorized lookup through
either tool for verified 0.2.4 receipts. V6 and V7 remain open for candidate
verification. [0.2.4 receipt evidence](requirements/1.0/evidence-gaps.md#published-024-durable-receipt-check)

`1.0-01` is complete. The maintainer approved advertising the exact mutation
request branches and adding ty's requested `document_version` to rename
preview files. The PRD and public contract record the choices. V1 and V2
remain open for candidate verification. [Published-wheel check](requirements/1.0/evidence-gaps.md#published-024-schema-and-preview-check)

The maintainer reviewed the roadmap breakdown. It contains eight milestones
and 40 labeled agent-turn definitions, with a completion check and requirement
reference for each turn. Cite the ID plus the tool, platform or workload when a
turn repeats. Use the traceability matrix and evidence-gap assessment to pick
up the relevant scope and prior evidence. [Agent-turn backlog](../ROADMAP.md#proposed-agent-turns) ·
[Traceability matrix](requirements/1.0/traceability.md) ·
[Evidence-gap assessment](requirements/1.0/evidence-gaps.md)

## Historical checkpoint — December 15, 2026

Observed at 23:28 UTC. Before this handoff sync, `main` and `origin/main`
matched at `a8f1f0f99bc219afb5d543ea3bb736f46067e174`. That roadmap checkpoint
passed product CI on Linux, macOS and Windows and documentation CI. The
proposed PRD entered `main` at `e4fd0e1db409db732b76c78fc2345fd1bc41771f`.
Formal PRD approval is pending. The appraisal and December 14 handoff record
the approved discovery direction.
[Proposed PRD](requirements/1.0/prd.md) ·
[Appraisal](discovery/2026-12-14-1.0-product-discovery-appraisal.md) ·
[Discovery handoff](handoffs/2026-12-14-1.0-prd-discovery.md) ·
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49657205380) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49657204902)

The latest published product is `0.2.4` at
`b959bbec2f81b5ce146234fb4f8d3436331cb07d`. The published artifacts and docs
passed release verification, including the fresh PyPI-installed Codex
quickstart. Product metadata on `main` is `0.2.4`.
[Release evidence](evidence/2026-12-13-release-qualification.md#verified-024-release) ·
[Changelog](../CHANGELOG.md) · [Tagged manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.4/)

The `maintenance/gzlite-0.25.0` worktree holds the uncommitted `0.2.5`
patch for the starter update and eight transitive dependency updates. Local
verification and project-scoped native skill discovery passed. Its remaining
checks are exact-commit CI, artifact rehearsal and product release
qualification. The receipt is in that worktree at
`docs/evidence/2026-12-15-dependency-update.md`.

### Toolchain on main

Use managed CPython 3.14.11 and uv 0.13.15 for the reference gate. The lock
selects ty 1.4.0 and MCP 2.3.0. `main` adopts GZ Lite 0.23.0 and independently
pins gz-skills 0.16.3. Backplane is disabled. The four hooks and CI govern
product verification. Revisit the optional GZ Lite verifier once it supports
the project's direct unittest hook. [gz-skills selection](gz-skills-python.md#current-project-selection) ·
[GZ Lite #30](https://github.com/tvproductions/gzlite/issues/30)

## Historical resume point — December 6, 2026 (America/Chicago)

Observed **2026-12-07 00:25 UTC** on the primary checkout, branch **main**.
The starting commit `7f90fded0325b39976dd72e5823395879d78f1b7` matched
`origin/main` and passed [three-platform CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/47720581602).
The pending worktree contained the locked cognitive tool, behavior-preserving
refactors, and related evidence and guidance. The user requested this handoff
and Git sync after the cognitive check passed. The final sync response records
the new commit, hosted CI and alignment.

**Latest result:** the published, locked `gz-mindload` 0.1.1 passed 42 independent
fixtures. After remediation, all 624 functions in `src`, `tests` and `tools`
meet ceiling 15, with zero discovery errors. The local four-hook gate, sdist and
wheel verification, 29 engineering utility tests, C901, Lizard, and four import
contracts passed. [Cognitive verification receipt](evidence/2026-12-06-cognitive-baseline.md)

**First action:** read the [releasability assessment](evidence/2026-11-14-releasability-assessment.md)
and resume Superpowers brainstorming at the unresolved docs-hosting choice for
the PyPI, GitHub releases, GitHub Pages and Read the Docs delivery work.
The agent recommended Pages for discovery/quickstart and RTD as the canonical
versioned manual; a full manual on both is the alternative. **The user has not
selected either.** Expected next result: a bounded design and actionable readiness
backlog, separating user decisions from recommendations. This is a design
continuation, not approval to implement/publish or create external projects.

The user set a pre-1.0 target of **at least 0.2.0** for the consumability scope.
GitHub has no product releases or tags, and PyPI had no published product at the
last check. Package, runtime and lock metadata remain **0.1.0** for development.
Version completed backlog items appropriately; do not freeze every future item
in one unpublished bundle. The starter is already handling the shared versioning
correction separately. The [December 1 maintenance receipt](evidence/2026-12-01-dependency-update.md)
records the subsequent GZ Lite 0.15.0 migration, toolchain refresh and acceptance limits.
The [December 6 maintenance receipt](evidence/2026-12-06-dependency-update.md)
records the GZ Lite 0.19.0 freshen, current toolchain and outstanding verifier gaps.
The [December 7 maintenance receipt](evidence/2026-12-07-dependency-update.md)
records the three transitive upgrades and approved project-only Codex config
repair at the same GZ Lite release.
Keep Backplane disabled and preserve native manager caches.

**T0–T11 implemented; T12 cognitive check passed; T13 NOT RUN.** Reconcile the
remaining engineering and capability evidence against the final candidate for
strict acceptance. In particular, the previous model-driven Codex evidence used
ty 0.0.104. Repeat the installed Codex checks with ty 1.2.0 and current candidate
bytes when completing acceptance. The optional starter verifier still rejects
the isolated semantic test fixture, and the stricter upstream ty profile trial
reported 128 diagnostics. The current project gate remains in force. No tag
or public publication of gz-mcp-lsp is authorized.

### Historical findings and proposed work

The [assessment](evidence/2026-11-14-releasability-assessment.md) contains source
references, service observations and recommendations. Carry forward:

- No product tags/releases, publishing workflows, docs generator, Pages deployment
  or RTD configuration. Pages is disabled. PyPI/RTD public lookups returned 404;
  names/ownership/accounts remain unverified. No deployment environments returned;
  review release protections rather than assuming they are established.
- Clean product wheel; metadata/URLs/registry-facing README need work. Ty requires
  separate provisioning. Consumer dependency resolution does not follow uv.lock
  automatically; prove a clean install through an actual Codex query.
- Create maintained onboarding/tool/configuration/recovery/support docs. Host
  roles, generator/theme and exact docs dependency pins remain undecided.
- GitHub's read-only description and package awaiting-approval docstring are stale.
  Review sdist historical handoffs/engineering config while retaining notices,
  source-build and meaningful-test requirements. Consider a direct --version CLI.
- Proposed order: authority/version reconciliation; installation/package polish;
  documentation; publication automation; rehearsal and registry-installed proof.
  These are recommendations, not completed or implementation-approved backlog.

### Historical evidence and boundaries

- [November 14 native receipt](evidence/2026-11-14-native-acceptance.md) and JSON:
  Codex 0.169.0/default gpt-6.1-sol with ty 0.0.104; fresh runtime-only installation
  outside checkout; seven model reads, disabled denials, five mutation calls with
  programmatic approval/denial, exact bytes/fresh semantics and four failure/EOF
  scenarios pass on macOS arm64. User config unchanged; no GUI-click claim.
- [Exact native-evidence base CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/43626902632)
  passed a0a0e5184558031fe6911b0e3e8d42ef326616f9 on Linux x86_64, macOS arm64,
  Windows AMD64: 189 tests per lane, POSIX skip 1, Windows skip 26. Windows writes
  remain unsupported. This prior CI does not certify this new handoff commit.
- [November 14 dependencies](evidence/2026-11-14-dependency-update.md): ty 0.0.104,
  Grimp 3.20, 103-entry universal inventory, local gate, 29 utility regressions,
  import-contract controls and zero-known-vulnerability audit at observed inputs.
- [November 13 maintenance](evidence/2026-11-13-dependency-update.md) and
  [November 11 engineering acceptance](evidence/2026-11-11-engineering-acceptance.md)
  preserve deeper measurements, findings, coverage, bounded mutation and acceptance
  traceability. Reuse unchanged-input evidence; do not reissue dated freshness.
- [gz-mindload 0.1.1](https://github.com/tvproductions/gz-mindload/releases/tag/v0.1.1)
  is the independently qualified engine. The [consumer contract](engineering/cognitive-integration.md)
  gives the on-demand qualification and corpus commands. The
  [shared starter issue](https://github.com/tvproductions/gzlite/issues/1) tracks
  upstream adoption independently of this product's passing corpus.

The runtime [specification](superpowers/specs/2026-10-28-semantic-navigation-design.md),
[plan](superpowers/plans/2026-10-28-reference-parity.md),
[acceptance matrix](discovery/acceptance-matrix.md) and
[execution evidence](evidence/2026-11-01-execution.md) retain their existing-behavior
contracts. [ROADMAP.md](../ROADMAP.md) records the newer readiness direction and
current metadata separately from the unimplemented target.

### Historical environment and verification

Managed CPython **3.14.10**, standalone build **20261201**; uv/uv_build **0.13.13**,
uv minimum **>=0.13.6**; MCP **2.3.0**; Ruff **0.17.6**; ty **1.2.0**.
Use the project-pinned download metadata to provision the managed Python build.
Nested hooks must resolve the same supported uv.
That is tool provisioning, not application environment configuration. New clones
provision their own environment; ignored private probes/install paths are not
portable prerequisites.

Required gate: `uv sync --locked --all-groups`, four pre-commit hooks,
`uv build --no-sources`, `uv run --locked python tools/verify_distribution.py`.
Documentation-only sync may reuse checks on unchanged relevant inputs; normal
commit hooks stay enabled. The final synchronization response records fresh checks
and exact-commit CI. Deeper analysis stays outside the four hooks/routine CI.

Continue on main in the primary checkout. Linked implementation/reference-parity
at fc3fb7dfbecd6258c1141d6c300e04c1d8e90fa9 was observed and left untouched.
Use gh for GitHub and git for repository operations. Preserve native caches,
unrelated defaults, one-workspace/one-ty stdio, JSON application configuration,
no request-time installation, explicit operator writes/recovery and POSIX-only
writes. No hosted runtime, second server, generic LSP expansion or incidental
cleanup. Public package/docs hosting is the newly discussed delivery scope.
