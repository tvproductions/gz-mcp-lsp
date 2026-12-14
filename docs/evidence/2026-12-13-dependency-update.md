# Dependency maintenance, December 13, 2026

The [post-0.2.3 refresh](#post-023-refresh) below records the subsequent update-mode
run against the pending 0.2.4 worktree. The [release record](2026-12-13-release-qualification.md#024-qualification-and-delivery)
records the December 14 follow-up that resolved the gz-skills catalog gap.

The maintainer invoked `gzs-update-dependencies` in update mode at
`c43bfcc9ec42e649eb20c78e8e9ba6076d5298c6`. The starting checkout matched GitHub
`main`. The three-platform product checks, docs checks, and artifact rehearsal
passed for that commit. [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49125187336) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49125187290) ·
[Artifact rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49125213682)

## Selections

| Input | Before | Selected and latest stable |
| --- | --- | --- |
| Managed CPython | 3.14.10, build 20261201 | 3.14.11, build 20261211. Python 3.15.3 is the latest upstream minor family. The supported range remains `>=3.14,<3.15`. [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) · [Managed build](https://github.com/astral-sh/python-build-standalone/releases/tag/20261211) |
| uv and uv_build | 0.13.13 | 0.13.15. The executable floor stays at 0.13.6. CI, Read the Docs, and the build backend use the tested release. [uv](https://github.com/astral-sh/uv/releases/tag/0.13.15) · [uv_build](https://pypi.org/project/uv-build/0.13.15/) |
| Ruff | 0.17.6 | 0.17.7. The routine rule selection is the same. [Release notes](https://github.com/astral-sh/ruff/releases/tag/0.17.7) |
| ty | 1.2.0 | 1.4.0. The new uv integration floor is below the project's existing uv floor. The project uses neither the renamed coroutine rule identifier nor the Django integration affected by 1.3.0. [ty 1.3.0](https://github.com/astral-sh/ty/releases/tag/1.3.0) · [ty 1.4.0](https://github.com/astral-sh/ty/releases/tag/1.4.0) |
| sse-starlette | 3.7.1 | 3.8.0. The release changes close behavior for HTTP event streams. The adapter's MCP transport is stdio. The package-specific metadata and Simple API confirm 3.8.0, which the initial project-wide JSON response omitted. [Release notes](https://github.com/sysid/sse-starlette/releases/tag/v3.8.0) · [PyPI](https://pypi.org/project/sse-starlette/3.8.0/) |

The [registry inventory](2026-12-13-dependency-update.json) records the previous,
selected, latest stable and Python-compatible versions of all 113 locked registry
packages plus uv and uv_build. PyPI metadata confirms each selected version.
The nine other transitive changes are distlib 0.4.4 → 0.4.5, filelock 4.3.3 →
4.5.3, Grimp 3.20 → 3.21, idna 3.21 → 3.22, parso 0.8.7 → 0.8.8,
pip 26.3 → 26.3.1, platformdirs 4.14.9 → 4.14.10, python-discovery 1.9.10 →
1.9.12, and virtualenv 21.16.0 → 21.17.5. The wheel still declares only
`mcp==2.3.0` as a runtime dependency. MkDocs 1.6.1, pre-commit 4.7.0 and the
qualified gz-mindload 0.1.1 remain current. The four local pre-commit hooks use
project-locked tools. The synthetic fixture manifests define no dependency graphs.

The five GitHub Actions pins match the latest published releases and their
official commit SHAs. The existing runner labels and release environment
requirements remain in place.
[checkout](https://github.com/actions/checkout/releases/tag/v7.0.1) ·
[setup-uv](https://github.com/astral-sh/setup-uv/releases/tag/v10.4.2) ·
[upload-artifact](https://github.com/actions/upload-artifact/releases/tag/v7.0.2) ·
[download-artifact](https://github.com/actions/download-artifact/releases/tag/v8.0.2) ·
[PyPI publish](https://github.com/pypa/gh-action-pypi-publish/releases/tag/v1.14.3)

GZ Lite v0.22.0, Superpowers v7.1.0, gz-skills v0.16.0 and Backplane v0.4.0
match the latest published tags and the full revisions in the
[bundle lock](../../.gzlite/bundle.lock.json). A same-revision `freshen` preview
returned `current`, and the separate published starter's status showed no pending
files. Fresh Codex 0.177.4 sessions at the project root and under `src` discovered
all 37 expected skills, with the selected marketplace absent in an outside-project
control. Backplane remained disabled in the lite lane. Bootstrap verification
remains in the product's own three-platform workflow.
[GZ Lite](https://github.com/tvproductions/gzlite/releases/tag/v0.22.0) ·
[Superpowers](https://github.com/obra/superpowers/releases/tag/v7.1.0) ·
[gz-skills](https://github.com/tvproductions/gz-skills/releases/tag/v0.16.0) ·
[Backplane](https://github.com/tvproductions/superpowers-backplane/releases/tag/v0.4.0)

## Verification

- On macOS arm64 the running uv binary matched the upstream release asset.
  The managed Python archive matched its published SHA-256, and a fresh temporary
  uv installation reproduced the project's interpreter executable byte for byte.
  Both installations reported build 20261211. uv resolves the pinned Linux x86_64
  and Windows AMD64 builds from the same immutable metadata.
  [Download metadata](https://github.com/astral-sh/uv/blob/4beab086383cda16c11141168a697f9ef11197db/crates/uv-python-managed/download-metadata.json)
- Twice running `uv lock --upgrade` produced identical bytes. `uv lock --check`,
  `uv sync --locked --all-groups`, and `uv pip check` passed. The host environment's
  `uv pip list --outdated --format json` result was empty. An isolated uv 0.13.6
  invocation also passed `uv lock --check`. The separately exercised
  virtualenv produced a working Python 3.14.11 environment. Its offline bundled pip
  seed is 26.3, while the project's resolved pip is 26.3.1.
- Strict, hash-pinned `pip-audit` covered all 115 selections, including
  platform-marked packages and the two uv tools. It found zero known vulnerabilities
  and zero skipped selections.
- The four routine hooks passed using the same uv executable. The unittest hook ran
  197 tests with one platform skip, including real ty and outside-checkout installed
  integrations. `uv build --no-sources` built the sdist and wheel.
  `uv run --locked python tools/verify_distribution.py` passed identity,
  isolated import and typed configuration-error checks.
- Both strict MkDocs builds passed, including the Pages navigation checks.
  Actionlint 1.7.12 accepted the GitHub workflows. The 29 engineering utility tests,
  four import contracts, and deptry passed. Qualified gz-mindload passed 42
  qualification cases and measured 640 functions with maximum 15 and zero errors.
- Actual Codex CLI 0.177.4 used an outside-checkout wheel and separately
  provisioned ty 1.4.0 (`d4c667b08`) on the literal two-file quickstart fixture.
  One read-only definition call from a workspace path containing a space returned
  the exact `shared.py` URI, identifier start 0:4, and complete declaration.
  The installed probe wheel SHA-256 was
  `45cb9c95ae55ce8a3d62737e634b15366e2959cc32a62415ef374e3230654302`.

## Release scope

GitHub listed no product releases or tags, and the product's PyPI endpoint
returned HTTP 404. The [roadmap](../../ROADMAP.md) retains `0.2.0` as the first
release for consumer delivery. Package, lock, MCP, LSP, and the unreleased
changelog agree. The refresh preserves the nine-tool public contract and belongs
to the existing release scope.

Verification above covers the local maintenance worktree. The new candidate
requires exact-commit hosted CI, a new artifact rehearsal, and exact-artifact
Codex mutation and cleanup checks, strict G5, and T13. Publisher setup and
published consumer verification remain open. Publication awaits explicit
authorization.

## Post-0.2.3 refresh

Checked December 13, 2026 in America/Chicago (December 14 UTC) in update mode.
The starting worktree at `90a643413867bdae4faa5f6e0827b76f12ddc012` already
contained the approved GZ Lite 0.23.0 freshen and pending product 0.2.4 metadata.
The published product baseline remains `v0.2.3` at
`567c75f742d86ad39da6cd4633eeaf6d2fa8e215`. The
[pending patch](2026-12-13-release-qualification.md#024-qualification-and-delivery) covers compatible tooling
maintenance and preserves the nine-tool public contract.

- **Python and uv.** CPython 3.14.11 is the latest stable patch in the approved
  `>=3.14,<3.15` family. The latest stable upstream family is 3.15, with patch
  3.15.3. The pinned uv download metadata selects standalone build 20261211
  for the three CI platforms. uv and uv_build remain at their latest stable
  0.13.15, with the uv compatibility floor at 0.13.6.
  [Python downloads](https://www.python.org/downloads/)
  · [Managed metadata](https://github.com/astral-sh/uv/blob/4beab086383cda16c11141168a697f9ef11197db/crates/uv-python-managed/download-metadata.json)
  · [uv release](https://github.com/astral-sh/uv/releases/tag/0.13.15)
- **Package graph.** The PyPI Simple Index reconfirmed all 115 version rows in
  the existing [registry inventory](2026-12-13-dependency-update.json), including
  MCP 2.3.0, ty 1.4.0, Ruff 0.17.7, gz-mindload 0.1.1, all locked groups and
  platform branches, and uv and uv_build. Each selection matched the latest
  non-yanked stable version compatible with the selected patch. `uv lock --upgrade`
  reproduced the lock byte for byte, `uv lock --check` passed, `uv pip check`
  passed, and `uv pip list --outdated --format json` returned `[]`.
- **Advisories.** Strict pip-audit queried OSV for all 115 public selections
  using a hash-bearing requirements export and including platform-marked
  packages. It returned zero known advisories and zero skips. OSV mode checks
  advisory records for the pinned versions and checks hash presence.
- **Automation.** Seven action tags and their resolved SHAs match the existing
  workflows. The local hooks use the project lock. The Read the Docs bootstrap
  stays at uv 0.13.15 and its build runs with managed CPython 3.14.11.
  [Checkout 7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1)
  · [Setup uv 10.4.2](https://github.com/astral-sh/setup-uv/releases/tag/v10.4.2)
  · [Upload artifact 7.0.2](https://github.com/actions/upload-artifact/releases/tag/v7.0.2)
  · [Download artifact 8.0.2](https://github.com/actions/download-artifact/releases/tag/v8.0.2)
  · [Upload Pages artifact 5.0.0](https://github.com/actions/upload-pages-artifact/releases/tag/v5.0.0)
  · [Deploy Pages 5.0.1](https://github.com/actions/deploy-pages/releases/tag/v5.0.1)
  · [PyPI publish 1.14.3](https://github.com/pypa/gh-action-pypi-publish/releases/tag/v1.14.3)
- **Starter and discovery.** GZ Lite 0.23.0, Superpowers 7.1.0 and deferred
  Backplane 0.4.0 match their latest published releases and the full pins in the
  [bundle lock](../../.gzlite/bundle.lock.json). Read-only native verification
  checked the marketplace checkout and installed sources, found all 37 expected
  skills in fresh Codex CLI 0.177.4 processes at the root and under `src`, and
  confirmed the outside-project control and user configuration. Backplane is
  disabled and Codex is the configured host.
- **Pending gz-skills update.** The effective installation remains `0.16.2`
  at `a16178af1646932bb39c8960226807a2c40c136d`. The latest release, `0.16.3`
  at `d61f9805e63b261508f5507802e07bb3b18d658b`, clarifies handoffs and skill
  review procedures. The `0.16.3` tag's Codex catalog still selects `v0.16.2`.
  The upstream default branch catalog selects the `v0.16.3` tag, while the
  published GZ Lite catalog fixes the plugin at the full `0.16.2` SHA.
  Moving ahead requires a separately reviewed catalog that selects the full
  `0.16.3` SHA and preserves native project scope. Retain the verified bundle
  in the meantime. The maintainer can revisit when a published GZ Lite bundle
  carries the patch or a project-scoped full-SHA catalog is reviewed. Overall
  dependency freshness remains incomplete.
  [gz-skills 0.16.3](https://github.com/tvproductions/gz-skills/releases/tag/v0.16.3)
  · [Published catalog](https://github.com/tvproductions/gz-skills/blob/d61f9805e63b261508f5507802e07bb3b18d658b/.agents/plugins/marketplace.json)
  · [GZ Lite bundle](https://github.com/tvproductions/gzlite/blob/30427c5581e51d98cb6811907b911dd8a189d034/bundle.json)
- **Local validation.** The four-hook gate passed with 202 tests and one
  platform skip under managed CPython 3.14.11 and uv 0.13.15. The separately
  run engineering suite passed all 29 tests. Fresh release-candidate and
  hosted evidence are still pending for product 0.2.4.
