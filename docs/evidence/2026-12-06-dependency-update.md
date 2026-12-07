# Dependency update and GZ Lite freshen, December 6, 2026

The maintainer invoked update mode and approved freshen fingerprint
`8fb9cd1abad77219b78e4057f5d6fa7bcc68c33ad7bbb0065a7dbdb54b2df964`.
The product rollback point is `558a9b633f05d2ec0d97f55ec1ce56b25b62b3d3`.

## Python, dependencies and CI

| Input | Before | Selected |
| --- | --- | --- |
| Managed CPython | 3.14.10, build 20261201 | Same approved family and latest patch. [Python releases](https://www.python.org/downloads/source/) · [Managed builds](https://github.com/astral-sh/python-build-standalone/releases/tag/20261201) |
| uv and uv_build | 0.13.12 | [0.13.13](https://github.com/astral-sh/uv/releases/tag/0.13.13), uv floor `>=0.13.6` |
| ty | 1.0.0 | [1.2.0](https://github.com/astral-sh/ty/releases/tag/1.2.0) |
| setup-uv | v10.4.1 | [v10.4.2](https://github.com/astral-sh/setup-uv/releases/tag/v10.4.2) at `36300bab3f61b84e19f32b6bd26b7897f3c7e951` |
| actions/checkout | v7.0.1 | Same, at `3d3c42e5aac5ba805825da76410c181273ba90b1`. [Release](https://github.com/actions/checkout/releases/tag/v7.0.1) |

The [registry inventory](2026-12-06-dependency-update.json) records before,
selected and latest stable versions for all 101 locked registry packages, uv
and uv_build. The ten lock updates comprise ty and nine transitives.
Cryptography moves from 50.0.2 to 51.0.1, whose wheels use OpenSSL 4.1.1
independently of the managed interpreter's OpenSSL 3.5.10. MCP 2.3.0, Ruff
0.17.6, pre-commit 4.7.0 and all direct hygiene pins remain at the checked
stable versions. The four local hooks have no separate revision. The synthetic
fixtures have no independent lock graph, and there is no container or second
package ecosystem. [Cryptography release notes](https://cryptography.io/en/latest/changelog/#v51-0-1)

CPython 3.15.2 is the newer upstream family. The approved `>=3.14,<3.15`
range and managed build remain in use. The SDK schema tests continue to cover
the runtime annotation consumer under 3.14's deferred evaluation. The ty update
changes inference and LSP behavior, so the routine gate exercises both static
checking and installed queries and mutations using the actual upgraded binary.
No source adaptation was required. [Python 3.14 annotation semantics](https://docs.python.org/3.14/whatsnew/3.14.html#pep-649-pep-749-deferred-evaluation-of-annotations)

## Starter and native discovery

Freshened the lite project from GZ Lite 0.15.0 at
`417808a4f89d9b89f8610160b7a50780187bb126` to 0.19.0 at
`300fdf596d9109bc78a12272b458358e31162a9f`. A separate checkout at the peeled
release commit passed `gzlite validate`, and adopter `gzlite status` reported
`configured` with no pending managed files. The approved plan updated the Codex
marketplace, shared instructions and bundle lock. It archived the original lock
byte-for-byte under `.gzlite/migrated/` and retired the local `gzl-update` skill.
The project's existing release and handoff documents retain their authority.
[GZ Lite release](https://github.com/tvproductions/gzlite/releases/tag/v0.19.0)

The effective marketplace is `gzlite-0-19-0`. The official plugin tags still
resolve to the selected Superpowers v7.0.2, gz-skills v0.15.1 and Backplane
v0.4.0 commits. Backplane stays disabled and the pre-migration catalogs remain
historical rollback references. The installed marketplace checkout matches the
adopted release commit. Fresh Codex CLI 0.174.0 app-server sessions discovered
`gzlite:gzl-update`, `gz-skills:gzs-update-dependencies` and
`superpowers:using-superpowers` enabled from the expected versioned paths.
An outside-project session showed no skills from that marketplace. User config
was byte-identical and existing marketplace caches were used.
[Superpowers](https://github.com/obra/superpowers/releases/tag/v7.0.2) · [gz-skills](https://github.com/tvproductions/gz-skills/releases/tag/v0.15.1) · [Backplane](https://github.com/tvproductions/superpowers-backplane/releases/tag/v0.4.0)

Two starter conformance items remain open. The optional starter verifier rejects
`tests/fixtures/semantic_workspace/pyproject.toml` as competing tool configuration.
That file belongs to an isolated test workspace. Keep the project-owned unittest
hook and three-platform CI recipe while the maintainer reviews a fixture-aware
verifier. A separate trial with the upstream strict ty settings found 128
diagnostics across `src`, `tests` and `tools`. The established project ty gate
passes and remains in force. The maintainer can revisit the stricter profile
with a scoped remediation review. The freshen findings also name historical
references and old skill links whose pinned historical sources are intentional.

## Verification and release scope

- Two `uv lock --upgrade` runs produced identical bytes. `uv lock --check` and
  `uv sync --locked --all-groups` passed. `uv pip list --outdated` returned `[]`.
- Strict hash-pinned `pip-audit` found zero known vulnerabilities across all
  101 universal registry selections, with zero audit skips. The audit checked
  the two platform-marked entries without filtering them to the macOS host.
- The local gate passed on macOS arm64 with managed CPython 3.14.10 and uv
  0.13.13. Ruff check, Ruff format, ty and unittest passed. Unittest ran 189
  tests with one platform skip. The separate engineering suite passed 29 tests.
- `uv build --no-sources` built the wheel from the sdist. The distribution
  verifier passed archive identity and outside-checkout installed import.
  Hosted CI for these local changes and model-driven Codex requests against
  ty 1.2.0 remain unverified.

There is no published product baseline. Maintenance preserves the existing
nine-tool contract, with package, lock, MCP and LSP version metadata at 0.1.0.
The [roadmap](../../ROADMAP.md) governs the proposed pre-1.0 consumability
target of at least 0.2.0. Cognitive qualification is still unknown, strict G5
remains incomplete, and T13 is pending. The changes are local and unpublished.
