# Dependency maintenance, December 7, 2026

The maintainer invoked `gzs-update-dependencies` in update mode. The clean
starting revision was `7c1b7fd806ad8dd39334c43e8fd678980a9c966e`, which matched
GitHub `main` when checked. Linux x86_64, macOS arm64 and Windows AMD64 passed
for that starting revision. [GitHub Actions](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/47722522814)

## Dependency selections

| Input | Before | Selected and latest stable |
| --- | --- | --- |
| HTTPX2 and HTTPCore2 | 2.18.0 | 2.18.1. HTTPCore2 corrects TLS exception mapping in AnyIO and uses standard-library verification flags for Python 3.11 and 3.12 on Linux. HTTPX2 moves with HTTPCore2. [Release](https://github.com/pydantic/httpx2/releases/tag/v2.18.1) |
| Uvicorn | 0.55.0 | 0.56.0. Adds opt-in connection rotation and fixes HTTP response and shutdown behavior. The adapter uses stdio. [Release](https://github.com/Kludex/uvicorn/releases/tag/0.56.0) |
| Managed CPython | 3.14.10, build 20261201 | Retain the latest patch and managed build in the approved `>=3.14,<3.15` family. Python 3.15.2 is the latest upstream minor family. [Python releases](https://www.python.org/downloads/source/) · [Managed build](https://github.com/astral-sh/python-build-standalone/releases/tag/20261201) |
| uv and uv_build | 0.13.13 | Retain both. The uv executable's supported minimum remains 0.13.6. [uv release](https://github.com/astral-sh/uv/releases/tag/0.13.13) |
| GitHub Actions | checkout v7.0.1, setup-uv v10.4.2 | Retain both immutable CI revisions. [checkout](https://github.com/actions/checkout/releases/tag/v7.0.1) · [setup-uv](https://github.com/astral-sh/setup-uv/releases/tag/v10.4.2) |

The [registry inventory](2026-12-07-dependency-update.json) gives before,
selected, latest stable, Python constraints and source for all 102 locked registry
packages plus uv and uv_build. All direct pins stay at their checked stable
releases, including MCP 2.3.0, Ruff 0.17.6, ty 1.2.0, pre-commit 4.7.0 and
gz-mindload 0.1.1. The lock changes only the three transitive versions and their
artifact records. All three packages declare BSD-3-Clause and Python >=3.11.
The four local pre-commit hooks use the project lock. The
synthetic fixture manifests have no dependency graph of their own. The project has
one package ecosystem and no container base. The open Dependabot PRs for
CacheControl 0.15.0 and Pydantic 2.14.4 refer to versions already in this lock.

## GZ Lite and native discovery

GZ Lite [v0.19.0](https://github.com/tvproductions/gzlite/releases/tag/v0.19.0)
at `300fdf596d9109bc78a12272b458358e31162a9f` remains the latest release.
The independently published [Superpowers v7.0.2](https://github.com/obra/superpowers/releases/tag/v7.0.2),
[gz-skills v0.15.1](https://github.com/tvproductions/gz-skills/releases/tag/v0.15.1)
and [Backplane v0.4.0](https://github.com/tvproductions/superpowers-backplane/releases/tag/v0.4.0)
tags resolve to the revisions in the [bundle lock](../../.gzlite/bundle.lock.json).
The lite profile remains selected and Backplane stays disabled.

A separate checkout at the peeled GZ Lite tag passed `gzlite validate`. The
maintainer approved freshen fingerprint
`c4e92a6baf1766d31d21d8dfe339314cfee2c3c1b4da500109bac20a2df5facf`.
The helper added project-only disable entries for `superpowers@skills-first-starter`,
`gz-skills@skills-first-starter` and `superpowers@superpowers-dev`. A second
preview returned `current`, and `gzlite status` returned `configured` with no
pending files. The bundle lock and historical catalogs retained their revisions.

Fresh Codex 0.174.0 app-server sessions found the selected `gzl-update`,
`gzs-update-dependencies` and `using-superpowers` skills enabled from the
`gzlite-0-19-0` marketplace. The outside-project control found zero skills from
that marketplace. User configuration was byte-identical and native caches were
reused. This checks skill discovery. The optional starter verifier still
rejects the isolated semantic fixture's `pyproject.toml`, and the prior strict
ty profile trial remains open. The established project checks continue to apply.

## Verification and release scope

- Two `uv lock --upgrade` runs produced identical bytes. `uv lock --check`,
  `uv sync --locked --all-groups` and `uv pip check` passed using uv 0.13.13
  and managed CPython 3.14.10 on macOS arm64. The isolated environment's
  outdated-package query returned an empty list. Nested hooks used the same
  uv binary, verified against the GitHub release asset digest.
- `pip-audit` reported zero known vulnerabilities and zero skips across all 104
  exact, hashed PyPI selections. The audit used `--strict --require-hashes
  --disable-pip` against the universal export and two uv tool selections.
  Removing the host markers for this audit included Windows and other
  platform-marked dependencies in the advisory lookup.
- `uv run --locked pre-commit run --all-files --verbose` passed Ruff check,
  Ruff format, ty and unittest. Unittest ran 189 tests, including the installed
  real-ty integrations, with one Windows-only test skipped on macOS.
  `uv build --no-sources` built the wheel from the sdist.
  `uv run --locked python tools/verify_distribution.py` passed archive identity
  and outside-checkout installed import checks.
- The separate engineering utility suite passed 29 tests. C901, deptry and all
  four import contracts passed. Lizard measured 674 functions at a maximum of
  20. Locked gz-mindload 0.1.1 passed all 42 qualification cases, and all 624
  scored functions met ceiling 15 without discovery errors.

GitHub had no product releases or tags, and the PyPI product lookup returned
404. This refresh maintains the approved nine-tool contracts and fits the
unpublished 0.1.0 development scope. The package, lock, MCP server and LSP
client agree on 0.1.0. The [roadmap](../../ROADMAP.md) retains at least 0.2.0 for
the consumability work. Final candidate host acceptance, strict G5 and T13
remain pending. There is no hosted CI result for the local maintenance change.
