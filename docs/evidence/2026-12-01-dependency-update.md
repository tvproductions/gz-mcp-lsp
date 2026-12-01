# Dependency update and GZ Lite migration, December 1, 2026

Direct invocation of `gzs-update-dependencies` authorized the maintenance. The
maintainer separately approved migration fingerprint
`4de5cfa8459904f7e5762b8f28bd917a02067722f6f1474501e9a440e390ff99`.
The rollback point is product commit
`6a9437946605c15d5da17b38165d1965fe4ded31`.

## Python and CI selections

| Input | Before | Selected |
| --- | --- | --- |
| Managed CPython 3.14.10 build | 20261110 | [20261201](https://github.com/astral-sh/python-build-standalone/releases/tag/20261201), OpenSSL 3.5.10 |
| uv / uv_build | 0.13.8 | [0.13.12](https://github.com/astral-sh/uv/releases/tag/0.13.12) |
| Ruff | 0.17.5 | [0.17.6](https://github.com/astral-sh/ruff/releases/tag/0.17.6) |
| ty | 0.0.104 | [1.0.0](https://github.com/astral-sh/ty/releases/tag/1.0.0) |
| Coverage.py | 7.17.3 | [7.18.0](https://pypi.org/project/coverage/7.18.0/) |
| Import Linter | 2.16 | [2.17](https://pypi.org/project/import-linter/2.17/) |
| Lizard | 1.26.0 | [1.26.1](https://pypi.org/project/lizard/1.26.1/) |
| setup-uv | 10.3.3 | [10.4.1](https://github.com/astral-sh/setup-uv/releases/tag/v10.4.1) at `2a39bcff78b189a5800d31cfcf0205c7a3e8381e` |

The [registry inventory](2026-12-01-dependency-update.json) covers the 101 locked
registry packages, uv and uv_build. The resolver updated 25 locked selections,
including five direct development or hygiene tools and 20 transitives. A second
`uv lock --upgrade` produced the same bytes. `uv lock --check` and all-group
sync passed. The installed outdated query returned an empty result. The
hash-pinned audit covered 101 applicable selections with zero skips or known
vulnerabilities. Two universal entries have markers outside the macOS lane.

The Python range remains `>=3.14,<3.15` and the uv floor remains
`>=0.13.6`. Python 3.14.10 is the latest patch in the selected family.
Python 3.15.2 is the newer upstream family. The managed build and uv
were provisioned in task-local directories outside the checkout. MCP 2.3.0,
pre-commit 4.7.0 and checkout v7.0.1 at
`3d3c42e5aac5ba805825da76410c181273ba90b1` remain current. The two
synthetic fixture manifests have no independent dependency graphs. The four
local hooks have no independent action revisions. No second package ecosystem,
container, or vendored runtime binary is present.
[Python release index](https://www.python.org/downloads/source/)

ty 1.0 is the first stable release and changes type inference and LSP behavior.
The installed integration suite exercises the existing adapter contract
against that binary. The adapter continues to decline unsolicited edit and
command requests. The upgrade adds no MCP tool or public schema change.
Python 3.14 deferred annotations remain covered by the SDK schema tests.

## Starter configuration and native discovery

Migrated from starter v0.9.0 at `3f76acf0038b030bf5abd85ce4a419e890d3e420`
to [GZ Lite v0.15.0](https://github.com/tvproductions/gzlite/releases/tag/v0.15.0)
at `417808a4f89d9b89f8610160b7a50780187bb126`. The actual application of
the approved fingerprint ran on the clean baseline. The follow-up `freshen`
preview for the same source reported current, with no writes. Separate
published-checkout `validate` passed and product `status` reported configured
with no pending managed files. Project guidance points to `AGENTS-gzlite.MD`
and `gzl-update`. The bundle pins the linked ADR policy by source and content
hash. The previous product catalog files remain as legacy rollback references.
The active Codex config uses the immutable GZ Lite marketplace. The helper's
backup copies were reviewed and moved outside the checkout.

The lite choice and product-owned verification, JSON configuration and
supported path contracts carry forward. The bundle retains Superpowers v7.0.2,
updates [gz-skills to v0.15.1](https://github.com/tvproductions/gz-skills/releases/tag/v0.15.1)
and records [Backplane v0.4.0](https://github.com/tvproductions/superpowers-backplane/releases/tag/v0.4.0)
as disabled. The component commits in the bundle lock match the existing native
cache commits. Fresh Codex CLI 0.172.0 loaded `gzl-update`, Superpowers and
gz-skills from the expected project sources. The same marketplace was absent
from the outside-project control. The user configuration was byte-identical.

GZ Lite's shell-only verifier workflow remains pending. Running its verifier
from the separate published checkout exits 1 because it treats
`tests/fixtures/semantic_workspace/pyproject.toml` as a competing tool
configuration. That file is an intentional standalone fixture. Keep the
existing four-hook and three-platform CI definitions while the maintainer
reviews a fixture-aware verifier path. No starter helper dependency was added.

## Verification and release accounting

- macOS arm64 on managed CPython 3.14.10 build 20261201 and uv 0.13.12.
  Ruff check, Ruff format, ty and unittest passed. The unittest suite ran
  189 tests with one Windows-only skip. The separate 29 utility tests passed.
- Lizard 1.26.0 and 1.26.1 returned identical discovery and scores across
  648 functions, with maximum 20 and weighted mean 3.1944. The counting contract
  and ceilings remain. Import Linter kept all four project contracts and
  rejected each of four separate forbidden-import controls on disposable copies.
- Coverage.py measured 87.17% statement and 74.44% branch coverage in the
  parent process. The installed child processes run separately.
- The source-independent build and outside-checkout distribution check pass
  with migrated starter files in the sdist. Cross-platform exact-commit CI and
  actual Codex model and approval tests against ty 1.0.0 remain unverified.

GitHub releases and Git tags were empty when checked. Package, MCP server and
lock versions agree at **0.1.0**. This maintenance updates dependencies and
development configuration within the existing public contract. The
[roadmap](../../ROADMAP.md) retains the future **at least 0.2.0** consumability
scope and its pending decisions. Strict G5 stays incomplete with cognitive
measurement unknown, tracked in [GZ Lite issue #1](https://github.com/tvproductions/gzlite/issues/1).
T13 is pending. This work is local and unpublished.
