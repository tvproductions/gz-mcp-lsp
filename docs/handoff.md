# Project handoff

Review the [proposed 1.0 PRD](requirements/1.0/prd.md) and
[maintainer decision brief](requirements/1.0/maintainer-review.md).
The [December 14 discovery handoff](handoffs/2026-12-14-1.0-prd-discovery.md)
and [endorsed appraisal](discovery/2026-12-14-1.0-product-discovery-appraisal.md)
preserve the discovery record.

The [post-0.2.3 handoff](handoffs/2026-12-13-post-0.2.3.md) records the prior
release checkpoint.

## Current state — December 14, 2026

The latest published version is `0.2.4`, tagged at
`b959bbec2f81b5ce146234fb4f8d3436331cb07d`. GitHub Releases and PyPI serve the
reviewed artifacts. The published Codex quickstart passed from a fresh PyPI
install with separately provisioned ty.
[Release evidence](evidence/2026-12-13-release-qualification.md#024-qualification-and-delivery)

GitHub Pages and the tagged and stable manuals serve `0.2.4`.
[Quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/) ·
[Tagged manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.4/)

## Resume point

The [roadmap](../ROADMAP.md) records the proposed 1.0.0 outcome and
the published 0.2.4 baseline. The next decision is formal approval of
the PRD and its remaining contract and qualification choices. The
[traceability matrix](requirements/1.0/traceability.md) and
[evidence-gap assessment](requirements/1.0/evidence-gaps.md) support that
review. Implementation planning follows only after approval. The
[changelog](../CHANGELOG.md) records the shipped patch.

GitHub's description now matches the package summary. Dependabot PRs
[#6](https://github.com/tvproductions/gz-mcp-lsp/pull/6) and
[#7](https://github.com/tvproductions/gz-mcp-lsp/pull/7) were closed after
confirming their proposed Pydantic, pydantic-core and CacheControl versions
were already locked on `main`.

The locked ty 1.4.0 check passes with the strict profile. The prior trial
reported 129 diagnostics on 0.2.2. GZ Lite 0.23.0 adds opt-in verifier
declarations for independent fixture manifests and archived Markdown.
The project's four hooks and CI provide its product gate.
[GZ Lite #30](https://github.com/tvproductions/gzlite/issues/30)

The current toolchain is managed CPython 3.14.11 and uv 0.13.15, with ty 1.4.0
and MCP 2.3.0 from the lock. The [maintenance follow-up](evidence/2026-12-13-dependency-update.md#post-023-refresh)
records the registry and advisory checks. The independently pinned
[gz-skills 0.16.3 catalog](gz-skills-python.md#current-project-selection)
records the selected revision and the clean-checkout preparation procedure.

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
