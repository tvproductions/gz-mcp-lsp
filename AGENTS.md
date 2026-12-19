# gz-mcp-lsp

Read README.md, [AGENTS-gzlite.MD](AGENTS-gzlite.MD) and current revision evidence at
`docs/evidence/2026-10-28-design-revision.md` before work; initialization evidence
at `docs/evidence/2026-10-28-initialization.md` remains historical. The adopted starter
engineering policies in `docs/engineering/`, `docs/baseline-policy.md` and
`docs/versioning.md` remain authoritative. Historical starter implementation
instructions do not make its helper part of this product.

## Project authority

The approved product scope and acceptance criteria live in the
[design specification](docs/superpowers/specs/2026-10-28-semantic-navigation-design.md),
[parity assessment](docs/discovery/reference-parity.md),
[acceptance matrix](docs/discovery/acceptance-matrix.md) and
[implementation plan](docs/superpowers/plans/2026-10-28-reference-parity.md).

Use adopted Superpowers for feature design and gz-skills gzs-router for portable
engineering selection. The user explicitly selected lite through gzs-project-setup.
Keep Backplane disabled; preserve native manager caches and unrelated defaults.
Use `gzl-update` from the project-pinned `gzlite` plugin for starter maintenance. No gzkit lifecycle.
Project issues/PRs and review documents are the current planning authority.
Project architectural decisions live in [docs/decisions](docs/decisions/).

## Product constraints

Independent Python implementation using the official MCP Python SDK at its
MCP boundary. One workspace, one ty process, stdio only. Six-tool functional parity
includes diagnostics and guarded rename/edit; canonical navigation uses exact URI
and identifier position, retaining full/selection range distinction. Mutations are
disabled by default in the proposed runtime and require bounded operator authority,
preview/apply and recovery evidence. No unsolicited LSP applyEdit, execute-command,
code actions, generic filesystem management, request-time installation, hosted
infrastructure, general LSP framework or second language server.
No private source or project data in this public repository.

## Engineering and configuration

Python 3.14 family; exact verified managed patch 3.14.11 in `.python-version` and CI.
uv >=0.13.6 (CI pins 0.14.0), project-owned lock, src packaging and uv_build.
Centralize Python/tool metadata in pyproject.toml. Application settings will be project-owned JSON;
**no environment-variable-based application configuration**. This explicit product
rule overrides inherited suggestions for environment overrides. Native host config
retains its own format. No Makefile. unittest only, never pytest.
Preserve the existing product path contract, including supported workspace paths
containing spaces. Apply the new starter's application guidance to future
decisions under the approved product specification.

Apply the GZ Lite Ruff naming requirement in the routine check alongside
E4/E7/E9/F/I/UP/B/SIM/RUF. Preserve ceilings: C901 20,
qualified cognitive 15, Lizard function/module/overall 20. C901 and deeper checks
remain outside routine hooks/CI. Use locked `gz-mindload` for cognitive scoring;
complexipy remains a comparison tool.
Freshness, configuration, native discovery, Python acceptance and product
capability acceptance are separate conclusions. Missing evidence stays UNKNOWN.
Required missing/failed/stale results block strict adoption/release acceptance.
Do not replace policies with copied upstream profile defaults.

## Gate

```bash
uv sync --locked --all-groups
uv run --locked pre-commit run --all-files
uv build --no-sources
uv run --locked python tools/verify_distribution.py
```

The four hooks are Ruff check, Ruff format, ty and unittest. The unittest hook
runs tests/, including distribution, protocol, semantic/installed integrations
and pure edit-planning tests. Runtime mutations require explicit enablement and
remain unsupported on Windows.
The direct full-suite unittest hook and the project-owned three-platform CI
define this project's test cadence. Adopting the starter's focused hook,
parallel runner or canonical CI recipe is a separate engineering decision.
Inherited utility tests remain outside routine CI and run explicitly:
`uv run --locked --group hygiene python -m unittest discover -s tools/engineering -p 'test_*.py' -v`.
Verify relevant effective configuration, interpreter/tool provenance and artifacts
outside the checkout. Use the separate published starter checkout for helper
validation/configuration/status, with its own supported uv; never relabel product HEAD
as a starter revision. Product runtime has no starter dependency.

Every major including 1.0.0 requires a new PRD. Use SemVer for the eventual
CLI, configuration, schemas and behavior. No tag/release publication without
explicit authorization. Initialization is not release acceptance.

## Git synchronization

Use `gh` for GitHub reads and authorized writes, including `gh api`; use `git`
for repository operations, fetch and push. Prefer this CLI workflow over GitHub
connectors/browser automation unless the user requests otherwise.

Follow the starter's preserved Git synchronization ritual in
`docs/STARTER-AGENTS.md#git-synchronization-ritual`: inspect/fetch and review the
complete diff, run the gate with supported uv resolved consistently in nested
hooks, commit without bypass, push without force, observe exact-commit CI, and verify local/remote SHA
alignment. Report remaining gaps independently of Git sync. Keep changelog and
initialization evidence current. Do not manufacture CI receipt-only commit chains.

## Artifact boundaries

- `ROADMAP.md` tracks future intent from product strategy, backlog and milestones.
  Describe intended outcomes. Reprioritize or cut them as plans change. Put planned
  work here or in the issue tracker. Remove or archive each milestone when it ships.
- `CHANGELOG.md` tracks verified, shipped changes from Git history, merged PRs and
  release tags. Use the factual Keep a Changelog categories Added, Changed,
  Deprecated, Removed, Fixed and Security as applicable. Add an entry only after the
  corresponding change is implemented, committed and verified as shipped. Preserve
  published entries.
- Keep completed implementation details, acceptance checks and publication
  receipts in the existing release evidence. These product rules govern
  changelog timing when the starter's release procedure differs.

## Release planning and version advancement

PRDs guide major releases; selected work and requirements drive minor releases;
fixes drive patch releases. Follow the canonical starter policy at
https://github.com/tvproductions/gzlite/blob/300fdf596d9109bc78a12272b458358e31162a9f/docs/versioning.md#plan-releases-from-their-governing-work
and this project binding. Every major, including 1.0.0, requires a newly written
PRD defining that major's outcomes, requirements and acceptance criteria.

Before implementation planning, identify the release scope served by the work.
Keep a current release-scope record in the project's existing release authority.
Record the actual last published version, tag and revision or evidence of no
prior release. Include the proposed next version, governing requirements or fixes,
completed and remaining work, deferred work, compatibility and acceptance gates.
Reconcile completed work into the release evidence before closeout.
Missing scope/version evidence blocks release-preparation acceptance. Do not
silently shrink approved scope or include the entire future backlog in one release.

Apply SemVer to the complete selected scope since the published baseline.
After 1.0, incompatible contracts require major, compatible requirements/capability
or public deprecations require minor, and compatible fixes require patch. During
0.x, requirements/capability and incompatible changes require minor; compatible
fixes require patch. Multiple tasks in one release share its pending version.
An initial unpublished 0.1.0 may cover an explicitly selected first-release scope;
review scope growth instead of using unpublished status to avoid release accounting.
Keep metadata/runtime mirrors and affected lock metadata aligned when the
pending version is selected. Update the changelog after verifying publication.
Preserve published versions/tags, independent
product/template/plugin versions and existing release gates. These instructions
do not authorize publication or enable deferred Backplane.

### Required version decision checks

At requirements intake, planning and closeout, agents MUST derive the pending
target from the actual published baseline and the complete pending scope.
Identify the new major PRD, selected minor requirements or commitment corrected
by a patch. A ticket labeled fix cannot turn new requirements into patch work.
Use the highest required increment and reset lower components: 1.4.2 becomes
1.4.3 for fixes, 1.5.0 for compatible requirements, or 2.0.0 for a breaking
major guided by a newly written PRD. During 0.x, requirements drive 0.4.2 to
0.5.0; compatible fixes drive 0.4.3. Reuse an adequate pending target rather
than incrementing once per task. Reconcile version mirrors in the candidate and
update the changelog at publication closeout. Derive routine version numbers
from this policy.

Require a finite release outcome, included requirements, exclusions and an
acceptance gate, including for the initial 0.1.0. Assign future requirements
to later minor bundles. Preserve approved scope; ask only for unresolved
product decisions. Missing required PRD, scope or consistent version evidence
blocks the applicable planning and closeout claims as well as release preparation.
Report published baseline -> pending target, governing source, compatibility,
version agreement, completed/remaining/deferred work and publication status.
A selected target does not assert readiness or authorize publication. Use the
canonical policy's required-version-decision-procedure; keep the record in
existing project authorities rather than creating another tracker.
