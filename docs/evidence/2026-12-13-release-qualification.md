# Product release qualification and delivery

The technical candidate checks passed for
`f1cc226d78d672c5bc79cb2e5484e7a8add0a63f`, including strict G5 in the approved
platform scope. The maintainer accepted that commit for T13 and authorized
publication. On December 13, the first release went live as `v0.2.0`. The
public package bytes, documentation builds and clean PyPI installation passed
the delivery checks below. [0.2.0 release scope](#released--020)

## Exact candidate and artifact rehearsal

GitHub Actions run **49128144029** checked out `f1cc226` from `main`, built the
wheel from the source distribution, and uploaded one wheel, source archive and
manifest. The second job downloaded the same set, verified it and passed seven
manifest tests. An independent download matched the rehearsal output. The actual
artifact checks rejected a wrong commit, wrong version tag, substituted manifest,
extra file and a wheel with one byte changed.
[Rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49128144029) ·
[Artifact 16682142067](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49128144029/artifacts/16682142067)

| File | SHA-256 |
| --- | --- |
| `release-manifest.json` | `35e4671e24940a064d2a408802970a7e7614a7c22250316ac73b596fbd1c335b` |
| `gz_mcp_lsp-0.2.0-py3-none-any.whl` | `45cb9c95ae55ce8a3d62737e634b15366e2959cc32a62415ef374e3230654302` |
| `gz_mcp_lsp-0.2.0.tar.gz` | `8853cdbf3447987e26ce99fd12c50e7e785421f0f331a96ad7288a215bd6cad7` |

The retained Actions artifact expires March 13, 2027. The manifest records
`v0.2.0` as the intended tag. The downloaded archives passed the product's
distribution verifier for identity, the console entry point, typing marker,
required CLI source and tests, notices, and sole runtime requirement
`mcp==2.3.0`. A clean environment outside the checkout installed the
hash-pinned runtime graph and that wheel. Installed import origin and direct
URL point into the clean environment and to the downloaded wheel respectively.
Development tools were absent.

## Native host acceptance

The macOS arm64 probe used managed CPython 3.14.11 build 20261211, uv 0.13.15,
Codex CLI 0.177.4, official MCP SDK 2.3.0 at
`2118f14f8a19bc158d8a1cf90af58d85d187f849`, and separately provisioned
ty 1.4.0 at `d4c667b08fb337e0270f2ddebfd254b75c371803`.
The ephemeral Codex sessions launched the clean environment's
`gz-mcp-lsp --config /absolute/path/to/settings.json` over stdio and the
adapter launched its single configured ty executable. The probe used public
synthetic workspaces with spaces in their paths. The default user configuration
matched byte for byte before and after the native app-server checks.
[MCP SDK](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) ·
[ty](https://github.com/astral-sh/ty/releases/tag/1.4.0)

| Row | Observed result |
| --- | --- |
| H1 | Actual Codex called all seven read tools. Independent assertions confirmed complete definition source and exact selection, three reference sites with the decoy excluded, hover signature, empty diagnostics, document symbol, both ambiguous workspace matches, and three member implementations. Workspace bytes matched before and after. |
| Quickstart | Installed-wheel Codex called `definition` once at `consumer.py` position 2:9 and returned the exact `shared.py` URI, selection start 0:4, and complete expected declaration. |
| H2 | The disabled configuration returned `MUTATIONS_DISABLED` for both mutation tools and preserved every byte. In a fresh enabled session, the app-server sent five tool approval requests. The probe accepted rename preview, declined its first apply, accepted its retry, and accepted edit preview and apply. Both previews and the declined apply preserved all bytes. The approved rename changed the declaration and three importing packages. The approved edit changed only `value + 1` to `value + 2`. A fresh definition returned both changes. |
| H3 | Native app-server tool calls exercised a two-second host tool timeout with ty suspended, ty death, adapter death, and app-server stdin EOF. Each probe closed the host with exit zero, reaped the observed adapter and ty processes, and preserved the complete workspace byte map. |

An initial rename-preview control inherited Codex's automatic reviewer and
returned a successful preview with no client approval event. It preserved
workspace bytes. The passing H2 trial explicitly selected the app-server's
manual reviewer and supplied accept and decline responses from the test client.
This establishes programmatic native approval behavior. The approval clicks of
a human user remain outside this test.
[Codex App Server](https://learn.chatgpt.com/docs/app-server)

## Engineering and platform evidence

The four local hooks, archive and installed-import checks, and both strict
documentation builds passed. Exact-commit hosted CI passed all three product
lanes and the docs build. Each product lane ran 197 tests.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49127484158) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49127484186)

| Platform | Skip inventory and boundary |
| --- | --- |
| Ubuntu x86_64 and macOS arm64 | One Windows-only enabled-startup denial control skipped on each. Installed POSIX writes and recovery checks passed on both. |
| Windows AMD64 | 26 POSIX-only skips covering one installed write test, four mutation integration tests, four crash/recovery tests, five startup-recovery cases and twelve filesystem transaction tests. Installed reads, disabled denials and the Windows enabled-startup rejection ran. Windows supports reads only. |

| E3 check | Result |
| --- | --- |
| C901, Lizard, cognitive | Ruff C901 passed at 20. Lizard scored 690 functions, maximum 20, without function, module or project violations. gz-mindload 0.1.1 passed 42 qualification fixtures and measured 640 functions at maximum 15 with zero errors. |
| Coverage and bounded mutation analysis | The 197-test parent-process measurement recorded 87.47% statements and 74.54% branches with no excluded lines. Installed and crash subprocesses are separately asserted. Cosmic Ray's clean baseline passed on a disposable copy, and 13 of 13 `results.py` mutants were killed with no timeout or tool error. The source was restored. |
| Cohesion, Interrogate, Vulture | Reviewed runtime classes against responsibilities. Data carriers and asynchronous methods account for low or incomplete cohesion measurements. Interrogate measured 39.3% docstring presence. Vulture's 24 candidates were SDK decorators, unittest lifecycle methods and deliberate fixture symbols. |
| Bandit | Eight internal assertions and the controlled subprocess import were the nine LOW findings. Reviewed input validation and the single configured executable launch as in the baseline. |
| Engineering regressions, import contracts, dependency audit | The input-matched [dependency refresh](2026-12-13-dependency-update.md) verified all 29 utility tests, four import contracts, deptry and a hash-pinned audit of 115 selections with zero findings or skipped packages. |

## T13 review

The behavioral reference remains Isaac Phi's independent
`mcp-language-server` v0.1.1 at `46e2950b7969334780675e7797e13f140d2d42ac`.
The approved design and implementation approval authorize behavioral parity with
exact URI and position schemas, operator-enabled recovery on POSIX, and
conservative saved-file reconciliation. The production scope remains one
workspace, one ty, stdio and nine tools. Qualified cognitive evidence and the
project-scoped native gz-skills selection at the locked revisions satisfy the fourth
design decision. [Reference and attribution](../discovery/reference-parity.md) ·
[Approved design](../superpowers/specs/2026-10-28-semantic-navigation-design.md#human-review-decisions-and-execution-boundary) ·
[Implementation approval](2026-11-01-execution.md)

Reconciliation used the [row-by-row test mapping](2026-11-11-engineering-acceptance.md#acceptance-traceability)
and repeated the candidate-sensitive gates at their user-visible seams.

| Matrix rows | Qualification evidence |
| --- | --- |
| P1–P6 and S1–S6 | Exact-commit source extraction, direct-ty comparison, diagnostic repair, symbol, UTF-16 and edit tests, plus H1 semantic assertions and H2 fresh post-write definition. The six reference behaviors and three supported extensions are observed. |
| C1–C5 and D1–D3 | Exact-commit SDK, framing, session and workspace tests, plus the installed CLI and H3 lifecycle results. Generation checks bind positions to saved bytes, external targets expose metadata, and the adapter never accepts unsolicited edits. |
| W1–W8 | H2 and the exact-commit POSIX planner, transaction, retry and installed recovery tests prove the approved disabled-by-default, preview/apply and durable recovery boundary. Noncooperating external writers can require recovery, and separate file replacements expose intermediate states to outside readers. |
| H1–H3 | Passed on the native macOS arm64 Codex host using the exact downloaded wheel. Linux and Windows evidence comes from their exact-commit installed CI lanes. |
| E1–E5 | Exact interpreter and lock, three-platform tests, clean installed artifacts, deeper engineering evidence and native plugin discovery passed for the approved scope. MIT and Isaac Phi attribution remain in the archives. The two changed runtime transitives, idna 3.22 and sse-starlette 3.8.0, declare BSD-3-Clause. [idna](https://pypi.org/project/idna/3.22/) · [sse-starlette](https://pypi.org/project/sse-starlette/3.8.0/) |
| STOP | The maintainer accepted the exact `f1cc226` candidate for the bounded milestone. |

## Delivery prerequisites

- GitHub reports `main` as protected against force pushes and deletion,
  including for administrators. The `github-release` and `pypi` environments
  limit deployments to protected branches and require approval from the
  authenticated maintainer `ahuimanu`. The maintainer can review a deployment
  they initiate. The publishing workflow also checks the protected default ref,
  exact push CI and reviewed release manifest. [Branch settings](https://github.com/tvproductions/gz-mcp-lsp/settings/branches) ·
  [Deployment environments](https://github.com/tvproductions/gz-mcp-lsp/settings/environments)
- GitHub Pages is enabled in Actions mode with HTTPS enforced. The
  `github-pages` environment allows only `main` and requires maintainer review.
  The [manual Pages workflow](../../.github/workflows/pages-release.yml)
  passed Actionlint, locally verified an annotated tag and rejected a mismatched
  commit, a lightweight tag and an unprotected ref. Its strict build passed with
  the production Pages and tagged-manual URLs. GitHub registered it on protected
  `main` at `5f4fab5`, where product and documentation push CI passed. The
  deployment workflow selects the accepted tagged commit `f1cc226`.
  [Pages settings](https://github.com/tvproductions/gz-mcp-lsp/settings/pages) ·
  [Workflow commit checks](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49131687616) ·
  [Documentation CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49131687745)
- The maintainer registered a pending PyPI Trusted Publisher for
  project `gz-mcp-lsp`, owner
  `tvproductions`, repository `gz-mcp-lsp`, workflow `release.yml` and
  environment `pypi`. The first authorized upload created the PyPI project.
  [Pending Trusted Publishing](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
- Read the Docs imported the public Git repository manually. Build 36614087
  passed from `main` at `5f4fab5`, and the public `latest` quickstart returned
  the documented candidate instructions. A manual rebuild synced the release
  tag and the tagged version was activated on Read the Docs.
  [Read the Docs build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36614087/) ·
  [Preview quickstart](https://gz-mcp-lsp.readthedocs.io/en/latest/quickstart/)

## Published channels and registry install

The remote annotated tag `v0.2.0` peels to
`f1cc226d78d672c5bc79cb2e5484e7a8add0a63f`. The artifact guard and both
reviewer-protected publication jobs passed in run 49133948627. The GitHub
release is public and final. Its manifest, wheel and source archive matched the
retained qualification downloads byte for byte. The PyPI 0.2.0 API reported
the same wheel and source archive SHA-256 values as the manifest, and both
public PyPI downloads also matched byte for byte.
[Promotion run](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49133948627)
· [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.0)
· [PyPI version](https://pypi.org/project/gz-mcp-lsp/0.2.0/)

The protected Pages workflow ran from `main` at `5f4fab5`, built the
accepted tag and published deployment 8515590464. The public landing page
and quickstart returned HTTP 200, identified `0.2.0` and linked to the tagged
manual. Read the Docs built the tagged manual in build 36614429 and the stable
manual in build 36614398, both from the accepted tag. Both public URLs loaded.
[Pages run](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49133951528)
· [Quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/)
· [Tagged manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.0/)
· [Stable manual](https://gz-mcp-lsp.readthedocs.io/en/stable/)

On macOS arm64, uv 0.13.15 installed `gz-mcp-lsp==0.2.0` from the PyPI
simple index with an empty cache into a disposable managed CPython 3.14.11
environment outside the checkout. The 29 installed distributions included
MCP SDK 2.3.0, and `uv pip check` passed. A separate environment provided
ty 1.4.0 at `d4c667b08`. Ephemeral Codex CLI 0.177.4 launched the installed
adapter with explicit JSON settings and the synthetic workspace's space-containing
path. Codex made exactly one `definition` call for `consumer.py` at line 2,
character 9. It returned the exact `shared.py` URI, identifier start 0:4 and
complete expected declaration, with distinct full and selection ranges.
[Release plan](../superpowers/plans/2026-12-13-pre-1.0-release-readiness.md#task-5--publish-and-verify-the-consumer-path-r5)

## 0.2.4 qualification and delivery

Published baseline [0.2.3](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.3)
resolves to `567c75f742d86ad39da6cd4633eeaf6d2fa8e215`. The compatible
maintenance scope refreshes the project-scoped starter and the policy links
shipped in the source archive. The governing changes are the approved GZ Lite
0.23.0 freshen and the independent gz-skills 0.16.3 update. GZ Lite 0.23.0 adds
verifier support for independent fixtures and archived Markdown.
[GZ Lite release](https://github.com/tvproductions/gzlite/releases/tag/v0.23.0)

- **Completed.** Applied fingerprint
  `b252d76b05129576c0d9de9bef7c1cb46ce4af4303fe3419f7da6fceb3d6be91`
  at starter revision `30427c5581e51d98cb6811907b911dd8a189d034`. The prior
  lock and guide are under `.gzlite/migrated/freshen-8a7790edbf48/`. The
  helper reported `configured` immediately after apply. The 42 project-owned
  guide links and three documentation index links were checked at the new
  revision. The final helper status flags the customized guide as a template
  difference. Package, lock, MCP and LSP metadata agree on `0.2.4`.
- **Codex.** The guard verified the pinned sources and 37 skills in fresh
  Codex CLI 0.177.4 sessions at the project root and under `src`. Discovery
  outside the checkout matched its baseline.
- **Optional verifier.** The 0.23.0 verifier stops on the archived starter
  README with the current product configuration. In a disposable copy,
  declaring the independent fixture and archived starter documents cleared
  the archive link checks. The verifier then rejected the direct unittest
  hook because it expects its own hook entry.
- **Compatibility and deferred work.** Preserve all nine tools, JSON settings,
  recovery formats and the four-hook gate. Backplane stays disabled. Adoption
  of the optional starter verifier as a product gate remains separate.
- **Independent gz-skills update.** The project catalog and bundle lock select
  gz-skills 0.16.3 at `d61f9805e63b261508f5507802e07bb3b18d658b`. Codex CLI
  0.177.4 loaded the 21 gz-skills entries from that exact native checkout at
  the root and under `src`, along with the 16 GZ Lite and Superpowers skills.
  The prior gz-skills binding is disabled for the project. The outside-project
  control and user configuration matched their baselines. This resolves the
  gz-skills gap in the [dependency follow-up](../evidence/2026-12-13-dependency-update.md#post-023-refresh).
  The source archive includes the Codex catalog. The starter status command
  flags the intentional override of its default gz-skills activation.
  [Release](https://github.com/tvproductions/gz-skills/releases/tag/v0.16.3)
- **Acceptance and publication.** The locked four-hook gate passed on
  managed CPython 3.14.11 with uv 0.13.15. Unittest ran 202 tests with one
  platform skip. The sdist, wheel and isolated installation checks passed.
  The source archive contains the active guide and bundle lock. Both strict
  documentation builds and their navigation checks passed. Before publishing,
  qualify the exact candidate with hosted product and docs CI, artifact
  rehearsal and the existing native and release checks. Publication requires
  separate authorization.
- **December 14 preflight.** An isolated source snapshot built both archives
  with 0.2.4 installation instructions. Both strict docs builds passed. On
  the local wheel, actual Codex passed the quickstart, all seven read tools,
  disabled mutations, approved and denied writes, and all four process
  cleanup scenarios. The 29 engineering utility tests, C901, Lizard,
  qualified cognitive checks, import contracts and deptry passed. The only
  runtime source changes from 0.2.3 are the two protocol version literals.
  That local snapshot predates the independent gz-skills update. Exact-commit
  hosted CI, artifact rehearsal and approval remain pending for the revised
  candidate. GitHub and PyPI still publish 0.2.3 as the latest release.
- **Release authorization.** On December 14, the maintainer requested release
  of 0.2.4. The candidate includes the versioned installation instructions.
  Publish the exact qualified artifacts through the approved promotion workflow,
  then verify the package registries, Pages and Read the Docs.

### Verified 0.2.4 release

Annotated tag `v0.2.4` resolves to `b959bbec2f81b5ce146234fb4f8d3436331cb07d`.
The same commit passed product CI on Linux, macOS and Windows, with 202 tests
per lane and 1, 1 and 31 platform skips respectively. Docs CI and the exact
artifact rehearsal passed. The approved manifest SHA-256 is
`f0b060c1c23c0fc28932e0f76114850a154b64bba7b27d424a831f2c3764576c`.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49234893512) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49234893343) ·
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49234936330/artifacts/16725719964)

The exact hosted wheel passed the native Codex quickstart, seven read tools,
disabled mutation calls, declined and approved writes, and four process cleanup
cases. The qualified cognitive engine measured 646 functions with a maximum of
15. Lizard measured 699 functions with a maximum of 20. C901, 29 utility tests,
four import contracts and deptry passed. OSV found zero known advisories and
zero skips across all 115 exact package and tool selections.

The maintainer approved the protected GitHub, PyPI and Pages deployments for
this source and manifest. GitHub and PyPI served byte-identical copies of the
qualified wheel and sdist. A fresh install of `gz-mcp-lsp==0.2.4` from PyPI
passed the documented Codex definition query with the exact target URI, start
position 0:4 and complete declaration. The Pages quickstart and the tagged and
stable manuals serve 0.2.4.
[Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49235328142) ·
[GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4) ·
[PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.4/) ·
[Pages deployment](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49235927579) ·
[Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36626607/) ·
[Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36626606/)

## 0.3.0 candidate scope

On December 18, 2026, the last published product was [0.2.4](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4)
at `b959bbec2f81b5ce146234fb4f8d3436331cb07d`. The published PyPI wheel and
GitHub release asset both identify SHA-256
`442e2d9f9c79b88a7db55cf846b9162fb340075ca3dfd9d0a81b10a728dd5d1b`.

The release roadmap selected **0.3.0** for
`1.0-01` and `1.0-04` through `1.0-06`. The installed catalog describes the
existing preview and apply branches for both mutation tools. Rename previews
add ty's requested `document_version`, and the existing snapshot version
keeps its meaning. Documented valid requests, JSON settings and recovery
formats remain compatible. Package, lock, MCP, LSP and installation examples
agree on 0.3.0. The originating-tool write authority, legacy receipt policy
and later stable-contract obligations remain future work.

The release requires the existing engineering gates, exact-commit product and
documentation CI, a retained wheel, sdist and manifest under
[ADR-0001](../decisions/ADR-0001-001-release-artifact-provenance.md), clean
installed checks, a side-by-side check of the affected published workflows,
and native Codex smoke. The reviewed artifact set needs explicit maintainer
acceptance before separately authorized publication. Record verified shipment
in the changelog after publication.

The first local gate timed out in the installed hover check before its first
hover result. The same check passed on its own with the locked tools. Its test,
fixture, and saved-workspace implementation match 0.2.4. The full gate must
pass before the release branch advances.

The December 18 freshness review checked 115 PyPI dependency and tool
selections. Newer stable releases exist for 19 selections, including uv and
uv_build 0.14.0 and ty 1.5.0. GZ Lite 0.27.0 is newer than the adopted 0.23.0.
Managed CPython 3.14.11 remains the latest release in the selected family.
The [December 19 scope](#december-19-maintenance-scope) records the refresh
selected for 0.3.0. The OSV dependency audit returned zero findings across
115 exact selections, with zero skips.
[uv](https://github.com/astral-sh/uv/releases/tag/0.14.0) ·
[ty](https://github.com/astral-sh/ty/releases/tag/1.5.0) ·
[GZ Lite](https://github.com/tvproductions/gzlite/releases/tag/v0.27.0)

The upstream urllib3 advisory ranges identify four vulnerabilities that affect
locked `urllib3==2.8.0`. Version 2.8.1 fixes all four. The lock resolves urllib3
through requests and pip-audit in the `hygiene` group only. OSV and PyPI's
version metadata returned no entries for that pin. The upstream advisories
establish the affected selection and block strict acceptance independently of
the empty audit result.
[urllib3 release](https://github.com/urllib3/urllib3/releases/tag/2.8.1) ·
[GHSA-rhw4-jf8v-p749](https://github.com/urllib3/urllib3/security/advisories/GHSA-rhw4-jf8v-p749) ·
[GHSA-8qhf-47q9-4g2j](https://github.com/urllib3/urllib3/security/advisories/GHSA-8qhf-47q9-4g2j) ·
[GHSA-3964-798m-7ccq](https://github.com/urllib3/urllib3/security/advisories/GHSA-3964-798m-7ccq) ·
[GHSA-c576-wqhc-7pm8](https://github.com/urllib3/urllib3/security/advisories/GHSA-c576-wqhc-7pm8)

### December 19 maintenance scope

The published baseline remains **0.2.4** at `b959bbec2f81b5ce146234fb4f8d3436331cb07d`.
The pending **0.3.0 minor** retains the approved installed-interface scope
from `1.0-01` and `1.0-04` through `1.0-06`. Include the compatible
dependency, toolchain and automation refresh as a separately reviewed change
in that release. The product version mirrors still agree on 0.3.0. Use
stash `90b31c4` to reuse compatibility findings and prior checks. Its
December 15 versions and verification apply to that earlier input set. The
proposed 0.2.5 publication is superseded by this release sequence.

The December 19 review covered 113 resolved PyPI packages across runtime,
development, docs, and hygiene, plus uv and its build backend. It found
22 newer stable selections whose distribution metadata allows Python
3.14.11. The table records the targets at review time. Regenerate the lock
with uv and verify the selected distributions and effective resolutions on
the supported platforms.

| Surface | Current → maintenance target | Official sources |
| --- | --- | --- |
| MCP runtime | `mcp` and `mcp-types` 2.3.0 → 2.4.0, `opentelemetry-api` 1.46.1 → 1.46.2, `python-multipart` 0.0.34 → 0.0.37 | [SDK release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) · [mcp-types](https://pypi.org/project/mcp-types/2.4.0/) · [OpenTelemetry](https://pypi.org/project/opentelemetry-api/1.46.2/) · [python-multipart](https://pypi.org/project/python-multipart/0.0.37/) |
| MCP runtime, HTTP dependencies | `sse-starlette` 3.8.0 → 4.0.1, `starlette` 1.10.0 → 1.11.2, `uvicorn` 0.56.0 → 0.58.0 | [SSE major release](https://github.com/sysid/sse-starlette/releases/tag/v4.0.0) · [SSE patch](https://github.com/sysid/sse-starlette/releases/tag/v4.0.1) · [Starlette](https://pypi.org/project/starlette/1.11.2/) · [Uvicorn](https://pypi.org/project/uvicorn/0.58.0/) |
| Environment and shared tooling | `filelock` 4.5.3 → 4.7.0, `platformdirs` 4.14.10 → 4.16.0, `python-discovery` 1.9.12 → 1.9.15, `PyYAML` 6.0.4 → 6.0.5, `virtualenv` 21.17.5 → 21.19.0 | [filelock](https://pypi.org/project/filelock/4.7.0/) · [platformdirs](https://pypi.org/project/platformdirs/4.16.0/) · [python-discovery](https://pypi.org/project/python-discovery/1.9.15/) · [PyYAML](https://pypi.org/project/PyYAML/6.0.5/) · [virtualenv](https://pypi.org/project/virtualenv/21.19.0/) |
| Routine tools | Ruff 0.17.7 → 0.17.8, ty 1.4.0 → 1.5.0 | [Ruff](https://pypi.org/project/ruff/0.17.8/) · [ty](https://github.com/astral-sh/ty/releases/tag/1.5.0) |
| Hygiene | `import-linter` 2.17 → 2.18, `lizard` 1.26.1 → 1.26.2, `markdown-it-py` 4.3.0 → 4.4.0, `multidict` 7.2.1 → 7.3.0, `pyparsing` 3.3.3 → 3.3.4, `urllib3` 2.8.0 → 2.8.1 | [Import Linter](https://pypi.org/project/import-linter/2.18/) · [Lizard](https://pypi.org/project/lizard/1.26.2/) · [markdown-it-py](https://pypi.org/project/markdown-it-py/4.4.0/) · [multidict](https://pypi.org/project/multidict/7.3.0/) · [pyparsing](https://pypi.org/project/pyparsing/3.3.4/) · [urllib3](https://github.com/urllib3/urllib3/releases/tag/2.8.1) |
| Resolver and build | Reference uv and uv_build 0.13.15 → 0.14.0. Preserve the uv >=0.13.6 floor and verify it against the refreshed lock. | [uv release](https://github.com/astral-sh/uv/releases/tag/0.14.0) · [uv_build](https://pypi.org/project/uv-build/0.14.0/) |
| Managed Python | Keep CPython 3.14.11 in the approved family. Move the immutable download metadata from build 20261211 to 20261215, as selected by the uv 0.14.0 source for Linux x86_64, macOS arm64 and Windows x86_64. | [Python releases](https://www.python.org/downloads/) · [uv metadata](https://github.com/astral-sh/uv/blob/5fa93ac02c84eea0a6dd6eb672562b94d79a75a6/crates/uv-python-managed/download-metadata.json) · [Managed build](https://github.com/astral-sh/python-build-standalone/releases/tag/20261215) |
| GitHub Actions | Move `actions/upload-pages-artifact` v5.0.0 → v5.0.1 at `184611a949513b20f61dfa428290541c8711cfdf`. The six other action pins match their latest release commits. | [Pages upload action](https://github.com/actions/upload-pages-artifact/releases/tag/v5.0.1) |

The MCP SDK release changes transport error types and adds optional protocol
features. Exercise the existing stdio handshake, tool discovery, typed
failures, cancellation and shutdown. Keep the official SDK as the sole
direct product dependency. The SSE major changes HTTP close behavior. The
installed stdio checks, package and license review cover its use as a runtime
dependency. Verify both the ty checker and the actual ty server with 1.5.0,
and use the verified server version in the installation examples. Update uv
reference pins in CI and Read the Docs together. Verify package resolution,
outside-checkout installs and builds with the new download size and
certificate behavior. The four upstream `urllib3` advisory ranges still
identify 2.8.1 as the fix. Recheck the rebuilt hygiene graph with upstream
advisory evidence and the universal audit.

**Starter preview at scope review.** GZ Lite 0.27.0 resolves to
`6d6b8bedf0e09e62d25f59578e495f25b7ba2727`. Its ordinary freshen preview
proposes six writes, including backups of the current managed files, and
would move gz-skills discovery from the independent project catalog to the
bundled source. The private three-way preview and status check stopped on
the adapted Codex configuration. The target also requires
routine Ruff `N` and project-owned unittest checks for package layout and
direct runtime declarations. The maintainer directed the project to follow
GZ Lite's engineering requirements, including routine Ruff `N`.
[Project instructions](../../AGENTS.md) and [Ruff configuration](../../pyproject.toml)
now reflect that decision. Complete the layout and declaration checks and
carry forward the established path-with-spaces contract. At scope review,
the GZ Lite 0.23.0 binding was retained pending an approved preview.
[GZ Lite release](https://github.com/tvproductions/gzlite/releases/tag/v0.27.0) ·
[Naming and layout rollout](https://github.com/tvproductions/gzlite/blob/6d6b8bedf0e09e62d25f59578e495f25b7ba2727/docs/superpowers/specs/2026-12-17-mandatory-adopter-naming-layout-design.md)

Superpowers 7.1.0 and independently selected gz-skills 0.16.3 match their
published commits. Backplane 0.4.0 remains disabled. Codex CLI 0.179.0 is
current and is the prior native candidate's tested host. Confirm project
skill discovery and installed product behavior separately on the reviewed
inputs. Keep the write-authority slice, typed outcome expansion, optional
starter verifier and mutable docs preview outside this maintenance change.
[Component lock](../../.gzlite/bundle.lock.json) ·
[Codex release](https://github.com/openai/codex/releases/tag/rust-v0.179.0)

**Completion gate.** Review a reproducible lock and exact tool provenance
with the project gate, deeper checks, advisory and license evidence, strict
docs builds, and supported-platform CI. Then rehearse a new artifact set and
repeat installed 0.2.4 compatibility and native Codex checks against it.
The December 19 scope review recorded inputs and enabled Ruff `N`. The
[execution record below](#030-maintenance-execution) tracks the approved
migration and resulting evidence.

### 0.3.0 maintenance execution

The 22 scoped PyPI and tool upgrades, managed Python download metadata
for build 20261215, and the Pages upload action update were applied. CPython
remains 3.14.11. Build, CI and Read the Docs use uv 0.14.0. The refreshed
lock resolved identically on repeat and also passed a locked check with
the supported uv 0.13.6 floor. The strict universal OSV audit checked 115
exact selections with zero findings and zero skips. The hygiene lock
resolves `urllib3==2.8.1`, the patched version in all four upstream ranges.
Product package, lock, MCP and LSP version mirrors remain 0.3.0.

The maintainer approved GZ Lite fingerprint
`6650096e3cd80ef3d3996992e9fdbc533582060e10166f676692a926c7b6dbfe`
and project-scoped Codex preparation. The pinned 0.27.0 helper at
`6d6b8bedf0e09e62d25f59578e495f25b7ba2727` applied it and verified fresh
project and nested discovery. The same 37 skills were discovered, using
the new catalog and the same gz-skills 0.16.3 and Superpowers 7.1.0
component revisions. Backplane stayed disabled and the user Codex
configuration hash matched before and after. The project-owned guide
continues to link to immutable upstream sources. The established support
for workspace paths with spaces remains a product compatibility exception.
The project maintainer owns that exception and revisits it when the public
path contract changes.

The root Ruff configuration enables `N`. The existing unittest hook runs
the standalone package layout and direct runtime declaration checks. The
declaration tests check imports inside `TYPE_CHECKING`, and deliberately
missing, unknown and malformed imports fail. The runtime's dynamic import
is the standard-library `fcntl` on POSIX, exercised by installed mutation
and recovery tests. The SDK wheel guard reads its reviewed exact pin from
the project manifest.

The Lizard 1.26.2 upgrade initially hit the review guard for 1.26.1. Both
engines measured the same 720 function locations in 75 files. One nested
test helper had a corrected qualified name and the same score, 3. All
function scores and aggregate values matched. The reviewed guard now
selects 1.26.2 with the same ceiling of 20.
Lizard now measures the Unicode inline-suite fixture at the same score as
its multiline equivalent. The qualification test records that improvement
and still checks malformed input and discovery failures.
[Lizard release](https://github.com/terryyin/lizard/releases/tag/1.26.2)

### 0.3.0 candidate verification

The pre-maintenance candidate was `5927abf283b3976cc5db0322d96208833481cfad` from
`release/0.3.0`. The normal commit hooks, source-independent build, isolated
distribution check and both strict documentation builds passed. Exact-commit
CI ran 209 tests per lane with zero failures. Linux and macOS each skipped a
Windows-only check. Windows skipped 32 POSIX write and recovery checks and
ran its denial controls. The build and rehearsal jobs verified the retained
artifact set. The independent download passed manifest verification against
the exact commit and archive identity and content checks.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50403897015) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50403896984) ·
[Rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50403897355) ·
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50403897355/artifacts/17274740302)

| Artifact | SHA-256 |
| --- | --- |
| `release-manifest.json` | `65f9da1bc9a0f2a9e17141538bd8a293527518436e83bcbade6ea5b3c1156617` |
| `gz_mcp_lsp-0.3.0-py3-none-any.whl` | `9a6b2f0156871d40263f3530203468024edc0fcb0aa2f3994944055bc11f5662` |
| `gz_mcp_lsp-0.3.0.tar.gz` | `711458ed441643da1affaefbb471bd940fffcc8c9e6bab92e62e8bdcf66cf4d5` |

Both verified wheels ran from separate runtime-only installs outside the
checkout with managed CPython 3.14.11, MCP 2.3.0 and ty 1.4.0. Both preserved
the nine-tool catalog and annotations, quickstart definition, disabled mutation
responses, and exact approved rename and edit bytes and modes. The candidate
catalog accepted both valid branches and rejected the checked malformed
requests. Real ty rename previews yielded `null` per target. With a controlled
explicit LSP version over the same ty edits, the candidate reported version
1 and both wheels rejected version 2 as a conflict. Preview and rejected
requests preserved all fixture bytes.

Native Codex CLI 0.179.0 with gpt-6.2-sol on macOS arm64 discovered the installed
catalog and used the wheel in the quickstart definition and a rename preview.
Programmatic approval admitted the preview, which returned both target
versions and preserved source. The hosted wheel hash matches the native
probe's wheel hash. The user Codex configuration hash matched before and after.

Deeper checks passed C901, the 42-fixture cognitive qualification and corpus
measurement (661 functions, maximum 15), Lizard (714 functions, maximum 20),
29 engineering utility tests, four import contracts and deptry. The focused
coverage run exercised 48 tests and measured 86% combined statement and
branch coverage across configuration, edit planning, the MCP interface and
mutations. The dependency and license inputs match 0.2.4. The direct upstream
advisory check supersedes the empty OSV result for urllib3. Bandit reported
nine low-severity findings.
The measured Bandit, cohesion, Vulture and docstring findings retain their
advisory disposition under project policy.

Strict release acceptance remains blocked by the freshness and advisory
findings above.
The maintainer has yet to accept the candidate or authorize publication.
The artifact expires March 18, 2027. The refreshed candidate below supersedes
this artifact set for acceptance.

### Refreshed 0.3.0 candidate

The reviewed candidate is `ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae` on
`release/0.3.0`, verified on December 19, 2026. The candidate commit matched
the remote branch tip at qualification. The retained GitHub Actions artifact
expires March 19, 2027. Local source-independent builds from the exact committed
tree produced byte-identical wheel and sdist files. The downloaded hosted
manifest was checked against the digest from the rehearsal job, and the
manifest verified the commit and both package hashes.
[Candidate build and rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50504572241) ·
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50504572241/artifacts/17316451774)

| Input or artifact | SHA-256 |
| --- | --- |
| `uv.lock` | `2fa9e9890e6f3f793dff5d3333f1d0744f94e69174a61d141f213cee3df49c45` |
| `release-manifest.json` | `1be37428b006038011cb2b7be90192eb7b4392eed465c3960bdbde5f59300404` |
| `gz_mcp_lsp-0.3.0-py3-none-any.whl` | `8e4f6538d3dfb506d15c4e2d30cb1b1da990c967247e45256a952c4e04ea8bbc` |
| `gz_mcp_lsp-0.3.0.tar.gz` | `a25f2d74a659136b6e39cdb7a165ffc59c2add408177260ca01299b91e61c8f0` |

All four local commit hooks passed. The first pre-commit run had green
unittest assertions but rejected concurrent worktree changes during the
starter migration. The settled commit passed all hooks. Hosted product CI
passed on Linux x86_64, macOS arm64 and Windows AMD64. Each job reported
213 tests including skips. Linux and macOS each skipped the Windows-only
case. Windows skipped 32 POSIX write and recovery cases and ran its denial
controls. Both strict documentation builds passed on the same commit.
C901, qualified cognitive scoring, Lizard, the 29 utility tests, four
import contracts and deptry passed. The seven updated runtime packages
retained their previous installed license classifications.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50504570997) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50504571053)

The hosted wheel passed an isolated installation and side-by-side replay
against the published 0.2.4 wheel. The prior wheel used MCP 2.3.0 and
ty 1.4.0. The candidate used MCP 2.4.0 and ty 1.5.0. The installed
comparison checked all nine tools and annotations, read request rules,
the two mutation request branches, disabled mutation results, exact
authorized edit and rename bytes and modes, and a fresh definition. The
first schema comparison exposed removal of SDK-generated display titles
from the read schemas. The recheck excluded only the JSON Schema title
annotations and matched the remaining schemas. Real ty previews returned
null document versions. The controlled explicit-version check returned
version 1 and rejected version 2 on both wheels without modifying source.

Native Codex CLI 0.179.0 with gpt-6.2-sol on macOS arm64 discovered all
nine tools from the hosted wheel. A model-driven definition matched the
quickstart fixture. A programmatically approved rename preview returned
both target version fields and preserved source. User Codex configuration
hashes matched before and after.

### 0.3.0 candidate acceptance

On December 19, 2026, the maintainer replied “yes” to the request to accept
the exact 0.3.0 candidate at `ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae`.
The review downloaded artifact `17316451774` from run `50504572241`
and verified the commit, wheel and sdist against manifest SHA-256
`1be37428b006038011cb2b7be90192eb7b4392eed465c3960bdbde5f59300404`.
The engineering, compatibility and native evidence for this set is recorded
above. The maintainer separately authorized publishing this set to GitHub
Releases and PyPI and deploying the release documentation on December 19.

### Verified 0.3.0 publication

On December 19, the annotated tag `v0.3.0` resolved to the accepted commit
`ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae`. Product CI passed on Linux,
macOS and Windows, and docs CI passed on the same commit on `main`.
Both protected publishing jobs passed. Downloads from GitHub and PyPI
matched the qualified wheel and sdist byte for byte. The GitHub manifest
also matched the accepted digest.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50507519655) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50507519616) ·
[Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50507528798) ·
[GitHub Release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.3.0) ·
[PyPI](https://pypi.org/project/gz-mcp-lsp/0.3.0/)

A fresh PyPI-only install with uv 0.14.0 and managed CPython 3.14.11
loaded 0.3.0 and MCP 2.4.0 outside the checkout. Codex CLI 0.179.0 with
gpt-6.2-sol and separately installed ty 1.5.0 resolved the read-only
quickstart definition to `shared.py` at 0:4, with the complete declaration.
The native test confirmed the source bytes and user Codex configuration
were unchanged. The protected Pages job passed. Its public quickstart
served the 0.3.0 and ty 1.5.0 install commands.
[Pages deployment](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50507688998) ·
[Public quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/)

The initial Read the Docs check returned HTTP 404 for `v0.3.0` and served
0.2.4 at `stable`. On December 19, a signed-in rebuild of `latest` synced
the tag and automatically queued the tagged and stable builds. Both passed
on `ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae`. Both public quickstarts
returned HTTP 200 and showed the 0.3.0 and ty 1.5.0 install commands.
[Tag sync build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36783424/) ·
[Tagged build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36783426/) ·
[Stable build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36783425/) ·
[Tagged quickstart](https://gz-mcp-lsp.readthedocs.io/en/v0.3.0/quickstart/) ·
[Stable quickstart](https://gz-mcp-lsp.readthedocs.io/en/stable/quickstart/)

## December 19 write-authority development replay

The following minor is expected to be **0.4.0** after 0.3.0 ships. Its
selected work binds applies and new receipt lookups to the originating tool
and preserves verified legacy recovery under
[`1.0-02`](../requirements/1.0/maintainer-review.md#decisions-for-formal-review)
and the [roadmap](../../ROADMAP.md#minor-releases-toward-100). Published
**0.2.4** at `b959bbec2f81b5ce146234fb4f8d3436331cb07d` remains the
release baseline. The active 0.3.0 version and the stable branch's 1.0.0
development identity are independent of this replay.

The `1.0-28` development replay passed eight cases on Ubuntu 24.04.5 LTS,
Linux x86_64 kernel `6.8.0-155-generic`, in a QEMU 11.2.0 guest. Workspace
and private state used the guest's ext4 volume mounted
`rw,relatime,discard,errors=remount-ro,commit=30`. The baseline and
development CLIs were installed into separate runtime-only environments
from the 0.2.4 runtime lock, with managed CPython 3.14.11 build 20261211,
MCP 2.3.0, separately provisioned ty 1.4.0, and uv 0.13.15. Both imported
from their installed environments. The Linux probe exited zero.

The published wheel matched SHA-256
`442e2d9f9c79b88a7db55cf846b9162fb340075ca3dfd9d0a81b10a728dd5d1b`.
The development wheel was built with `uv build --no-sources` from
`03d4241f1f3f526e5645c0407d007c4256392f24` and had SHA-256
`ad47b6c7239828ee379a549bb64eee2e0accdb428723d5fb3629b3dc0e207766`.
The installed 0.2.4 CLI produced the two live receipts. The tagged crash
fixture ran against the installed 0.2.4 package for cases requiring an
interrupted transaction. All source was synthetic and used canonical
workspace paths with spaces. [Published wheel](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4)

| 0.2.4 state | Development result |
| --- | --- |
| Committed edit and committed rename, each followed by later source changes | Each original receipt was available through both authorized tools with `semantic_state: "unchanged"`. Lookup preserved source bytes, file identity, modes and modification times. |
| Interrupted file replacement and missing receipt after a durable commit | Startup restored the interrupted transaction and returned `rolled_back`. It completed the missing receipt for the committed transaction while preserving the committed files. Both outcomes were retrievable through either authorized tool. |
| Interrupted transaction with disabled writes, corrupt journal, or conflicting source | Both tools returned `MUTATIONS_DISABLED` for disabled writes and `RECOVERY_REQUIRED` for corrupt or conflicting state. All three runs preserved source. Disabled startup also preserved the journal. |
| Preview without apply | Both tools returned `PLAN_EXPIRED` after restart and preserved source. |

The eight cases also passed on macOS arm64 using the same published wheel
and development source, with uv 0.13.9. An earlier macOS harness attempt
used the `/tmp` alias in request URIs and received `OUTSIDE_WORKSPACE`.
The successful run used canonical paths. Keep the exact-candidate upgrade
and same-tool replay, the remaining applicable write scenarios, and V6/V7
qualification open. The 0.3.0 maintenance and acceptance sequence still
precedes publication of the write-authority minor.

## 0.4.0 candidate scope

The published baseline is [0.3.0](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.3.0)
at `ae49f5ce3b9590e20bab6f3adaa3bc2654c12dae`. On December 19 the maintainer
authorized preparing the **0.4.0 minor**. The
[roadmap](../../ROADMAP.md#minor-releases-toward-100) and the approved
[receipt decision](../requirements/1.0/maintainer-review.md#decisions-for-formal-review)
define the selected requirements. The new authority rule changes accepted
behavior in the 0.x contract and requires a minor increment.

Apply and receipt lookup for new plans require the originating tool
(`1.0-22`, `1.0-27`). Verified legacy receipts remain available through either
authorized tool (`1.0-28`). Document the same-tool workflow and replay it
(`1.0-30`). Preserve default read-only operation, the request schema,
support for paths with spaces and the POSIX write boundary. The development
implementation is `03d4241f1f3f526e5645c0407d007c4256392f24`. Its eight-case
legacy replay passed on Linux and macOS. The exact-candidate verification
below covers the port onto the published baseline.

Qualify a source-independent artifact through product and docs CI, the existing
engineering gates, and installed macOS and Linux replay against published
0.3.0 and legacy 0.2.4 receipts. Cover the applicable preflight, commit,
rollback and restart cases in `1.0-23`–`1.0-26`. Verify same-tool retries,
zero source writes on rejected apply or receipt lookup, and the package,
lock, MCP and LSP version mirrors. Typed outcomes, broader semantic comparison,
freshness/lifecycle qualification and expanded native host support belong to
later roadmap releases. The 0.4.0 candidate is unpublished.

### 0.4.0 candidate verification

The candidate is `8956682eb0a4ff139b949daa4dbdaf3b05310727` on
`release/0.4.0`. Package metadata, lock metadata and the MCP and LSP version
mirrors agree on 0.4.0. The locked graph changed only in the project version.
On December 19, all 113 locked registry selections matched PyPI's current
versions. Python standalone build 20261215 and GZ Lite 0.27.0, gz-skills
0.16.3 and Superpowers 7.1.0 matched their current upstream releases.
Candidate preparation used uv 0.14.0 and managed CPython 3.14.11. A strict
OSV audit checked 115 exact registry and build-tool selections and reported
zero findings and zero skips.

All four commit hooks passed. Both local strict documentation builds, the
source-independent build and isolated distribution verification passed.
The 59 focused tests, 29 engineering utility tests, four import contracts,
deptry, C901, qualified cognitive check and Lizard passed. Cognitive scored
684 functions at maximum 15. Lizard scored 737 at maximum 20.
Exact-commit hosted product and docs CI passed. Each product lane ran 221
tests. Linux and macOS each skipped one Windows-only control. Windows skipped
39 POSIX write and recovery cases and ran its mutation denial controls.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50517682034) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50517681946)

The artifact build and rehearsal passed. The downloaded archive matched the
digest from the run's artifact metadata. The manifest verified the candidate
commit and both files. Both files matched a clean local build from the exact
candidate revision. The retained set expires March 19, 2027.
[Artifact rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50517683176) ·
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50517683176/artifacts/17321586702)

| Artifact | SHA-256 |
| --- | --- |
| `gz_mcp_lsp-0.4.0-py3-none-any.whl` | `8dbfa2366075f612c158fae77227ee7133f4172d183908d0b5c1818d527a1e54` |
| `gz_mcp_lsp-0.4.0.tar.gz` | `7a146b99596b1333eafff475a004a5b1d32098588d16359192918e6d903c10b1` |
| `release-manifest.json` | `02b618cc39c7af37dd3fe01bcf5db565c2387fb008643de2aee18391bb42608c` |

An isolated macOS arm64 install of the verified wheel reported MCP server
version 0.4.0 and listed all nine tools. The installed replay passed ten cases
for each published baseline, 0.2.4 and 0.3.0. It covered both tools' verified
legacy receipts, wrong-tool denial, same-tool retry before and after restart,
rollback, completed commit recovery, disabled startup, corrupt and conflicting
state, and preview expiry. The disposable fixture checked exact file bytes,
modes, identities and modification times for retries and denials. Baselines
used their locked MCP dependencies and ty versions (1.4.0 for 0.2.4 and 1.5.0
for 0.3.0). The candidate used MCP 2.4.0 and ty 1.5.0.

The same wheel and ten cases per published baseline passed on Ubuntu 24.04
x86_64 with kernel 6.8.0-155-generic, an ext4 guest filesystem, and QEMU
11.2.0. Both platforms used uv 0.14.0, managed CPython 3.14.11 and separate
runtime-only and ty environments outside the checkout. The candidate wheel
hash matched the retained artifact on both platforms.

Native Codex CLI 0.179.0 with gpt-6.2-sol discovered the nine tools and
resolved the quickstart definition from the installed candidate. A fresh
trial exercised programmatic approval of rename preview and apply, verified
the exact changed bytes, and retrieved the same receipt through the originating
tool without changing the bytes, inode or modification time. The first trial
verified a declined apply preserved the workspace. The model then declined to
attempt the requested wrong-tool call after that denial. Wrong-tool execution
is covered by the installed MCP replay. The probe preserved the user Codex
configuration.

The maintainer accepted `8956682` and authorized publication of 0.4.0 on
December 19. Publication preflight then found that the bundled README and
the versioned quickstart still instructed readers to install 0.3.0. Correct
those publication inputs and verify a replacement artifact set before
tagging. The latest published release remains 0.3.0.

### 0.4.0 replacement candidate

Commit `50ed0bd7b5682ff8c049c9784f052ea61f4436bd` corrects the versioned
install instructions and checks the package version in the README and both
rendered quickstarts. The new check fails on the original candidate. The
replacement passes the four commit hooks, both strict docs builds, all three
product CI lanes, an isolated install and definition query, and the artifact
build and rehearsal. GitHub's retained archive digest matched, and its
contents matched a clean, source-independent local build from that commit.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50518977448) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50518977467) ·
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50518977124/artifacts/17321972311)

The wheel differs from `8956682` only in the README text embedded in
`METADATA` and its `RECORD` entry. Its runtime files, metadata headers and
dependency declarations match byte for byte. The sdist differs in five
documentation and docs CI files and the generated `PKG-INFO`. The prior
installed macOS, Linux and native Codex results apply to the unchanged
runtime. The replacement artifact set expires March 19, 2027.

| Artifact | SHA-256 |
| --- | --- |
| `gz_mcp_lsp-0.4.0-py3-none-any.whl` | `21b049741e74877fa6d6eade93af16956a06b2589013f198f618519ad2cf2311` |
| `gz_mcp_lsp-0.4.0.tar.gz` | `1977a36bbecb6a19ba6fd5274384223b58798a52bb559287d7656199c8bc7729` |
| `release-manifest.json` | `d55430db94f942cdc653bb61f98e082cf4e1fb0cc5ca1fae3615a0d7b3b1d074` |

The maintainer accepted replacement commit `50ed0bd7b5682ff8c049c9784f052ea61f4436bd`
on December 19 and separately authorized publication of 0.4.0.

### Verified 0.4.0 publication

The remote annotated `v0.4.0` tag resolves to
`50ed0bd7b5682ff8c049c9784f052ea61f4436bd`. The protected GitHub and PyPI
publishing jobs succeeded on December 19. Independent downloads matched both
qualified package digests, and GitHub's manifest matched the accepted digest.
Product and docs CI passed for the exact release commit on `main` and the tag.
[Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50520213147) ·
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50520211698) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50520211781) ·
[GitHub Release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.4.0) ·
[PyPI](https://pypi.org/project/gz-mcp-lsp/0.4.0/)

PyPI's simple index briefly lagged its release API. A refreshed read of the
public index installed 0.4.0 and MCP SDK 2.4.0 in a clean, outside-checkout
CPython 3.14.11 environment. Native Codex CLI 0.179.0 with gpt-6.2-sol and
separately installed ty 1.5.0 discovered the nine tools, resolved the quickstart
definition to `shared.py` at 0:4, and completed an approved rename preview with
two version fields. The preview preserved the source bytes, and the probe
preserved the user Codex configuration.

The protected Pages deployment passed and the public quickstart served the
0.4.0 and ty 1.5.0 install commands. On Read the Docs a rebuild of `latest`
synced the tag and queued `v0.4.0` and `stable`. Both builds passed from the
tagged release commit, and both public quickstarts served the same pins.
[Pages deployment](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50520345148) ·
[Public quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/) ·
[Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36784437/) ·
[Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36784436/)

## 0.5.0 scope

The published baseline is [`v0.4.0`](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.4.0)
at `50ed0bd7b5682ff8c049c9784f052ea61f4436bd`. The [roadmap](../../ROADMAP.md#minor-releases-toward-100)
selects `1.0-07` and [AC-24–AC-29](../requirements/1.0/traceability.md) for
the next minor. The pending target is **0.5.0** because publishing the 15
typed failures, retry guidance and receipt semantics adds a client-facing
support commitment in the 0.x series. Preserve the existing wire envelopes,
request schemas, plan authority and receipt behavior.

Exercise all 15 domain codes at the MCP tool boundary, including both
retryability values for `TIMEOUT` and `WORKSPACE_BUSY`. Check redaction, empty
success, cancellation, verified rollback and committed bytes with unavailable
semantic refresh. Publish the tool reference and recovery guidance with the
eventual release. The existing release gate requires exact-commit checks,
installed-artifact and documentation qualification, and maintainer acceptance
before separate publication authorization. Direct ty comparison, broader
freshness and lifecycle qualification, and expanded native host support are
assigned to later minors.

### 0.5.0 typed outcome development verification

Local development started from `main` at
`91eb515e5a228e81928977f3c8d852c6ce5b71d6`. Package, lock, MCP and LSP
versions agree on 0.5.0. The dependency graph changed only in the product
version. The focused SDK and workspace run passed 28 tests on macOS arm64
with managed CPython 3.14.11 and uv 0.14.0.

The boundary fixtures exercise all 15 codes and both retryability values
for `TIMEOUT` and `WORKSPACE_BUSY`. An injected scan I/O failure originally
produced `PROTOCOL_ERROR` during the configuration pass. The same regression
now passes with non-retryable `WORKSPACE_BUSY`. The fixtures check equivalent
structured and text responses, suppressed private error details, and retained
numeric LSP codes where valid. They distinguish empty success, SDK cancellation,
rollback receipt delivery and a committed receipt with unavailable semantic
refresh. The rollback boundary fixture supplies a transaction receipt. The
filesystem tests separately exercise restoration. The
[tool reference](../user/tools.md#errors-and-retryability) and
[recovery reference](../user/recovery.md#resolve-an-interrupted-apply) explain
the caller actions.

Both strict documentation builds and the navigation checks passed. The 29
engineering utility tests, Ruff C901, qualified cognitive scoring and Lizard
also passed. The cognitive corpus scored 696 functions at a maximum of 15.
Lizard scored 749 functions at a maximum of 20, with no violations.
The routine unittest run passed 227 tests with one Windows-specific skip.
An initial hook run caught two typing defects in the new fixtures. The fixtures
passed ty after correction. A later hook run flagged a tracked evidence edit
made while unittest was running, even though unittest itself passed. All four
hooks passed on the settled rerun.
The source-independent sdist and wheel passed archive and clean-install
verification. The built wheel ran as MCP 0.5.0 from a clean environment with
the exported runtime lock and provisioned ty 1.5.0. It advertised nine tools,
returned hover information, redacted a missing-source error, and denied writes
without changing source in a workspace with spaces.

The bounded freshness check reused the December 19 locked registry scan from
0.4.0 because dependency selections match. The official sources for uv, MCP,
ty, Ruff, pre-commit, managed Python build metadata and enabled companion
plugins still reported the pinned release selections. GZ Lite now reports
0.28.1 while the project pins 0.27.0. Recheck the starter at candidate intake.
[GZ Lite release](https://github.com/tvproductions/gzlite/releases/tag/v0.28.1)

### 0.5.0 retained candidate checks

The reviewed development change was committed on `release/0.5.0` at
`93eddbeeddea8b91630b94d4c701faa01e00925e`. The four local commit hooks
passed using uv 0.14.0 and managed CPython 3.14.11. Exact-commit product CI
and documentation CI passed. Each product lane ran 228 tests. Linux and
macOS each skipped the Windows-only startup control. Windows skipped 39
POSIX write and recovery cases and ran its denial controls.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50535129541) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50535129533)

The candidate workflow built and rehearsed the exact artifacts. The downloaded
archive matched GitHub's artifact digest. Manifest verification tied both files
to `93eddbe`, and a source-independent build from a clean checkout of that
commit produced the same bytes. The verifier rejected the wrong commit, wrong
tag, substituted manifest digest, extra file and a modified wheel. The retained
artifact expires March 19, 2027.
[Build and rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50535129322) ·
[Retained artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50535129322/artifacts/17328083284)

| Artifact | SHA-256 |
| --- | --- |
| `gz_mcp_lsp-0.5.0-py3-none-any.whl` | `ba1d9d898794f30a317630e311a6522744ce8140dfd0ac6a3b381236501c921b` |
| `gz_mcp_lsp-0.5.0.tar.gz` | `5d24f6ad6545cdcba9c80b161bc423998522a9fe38440a53a941791c8ace837e` |
| `release-manifest.json` | `5567521b3f957ec36994a3bb5c5bf0398f97442b305235e0074ba0c630aebfff` |

The downloaded wheel and the verified published 0.4.0 wheel ran from separate
clean installations with the exported runtime lock and ty 1.5.0 on macOS arm64.
The nine tool schemas and annotations, seven read results, and four typed input,
source and disabled-write failures matched. The 0.5.0 install replayed both
0.4.0 originating-tool receipts after restart, rejected lookup under the other
tool, and preserved bytes, modes, inode and modification times. The Codex CLI
0.179.0 app-server discovered nine tools from the downloaded wheel, resolved the
quickstart definition to `shared.py` at 0:4, and delivered a redacted
`SOURCE_UNAVAILABLE` error. The native process closed at EOF and source and
user configuration hashes matched. That check used direct app-server requests
after Codex denied scratch project-local configuration in the ephemeral CLI
probe. It exercises native transport and discovery without a model turn.

The strict OSV advisory audit covered 115 exact registry and build-tool
selections, with no advisories or skips. All four import contracts and deptry
passed. Dependency and license inputs agree with the 0.4.0 baseline. This
candidate pins GZ Lite 0.27.0. Its results are retained as the baseline for
the replacement candidate with 0.28.1. GitHub and PyPI still publish 0.4.0.

### GZ Lite 0.28.1 maintenance

On `maintenance/gzlite-0.28.1`, the maintainer approved guarded Codex preparation
for fingerprint `0c1a46bae9e1d4ff55c62c3e02740244635a358544620f619deb5e5b12372947`.
The pinned 0.28.1 helper from a separate published checkout applied the four
reviewed paths. The annotated tag peels to
`6b7e8b3532b1bf1a282a77cb2e0c748bf6d1d4c5`. The guard verified project
configuration and fresh Codex installation and discovery at the checkout and
its nested path, with the outside-project control preserved. Superpowers and
gz-skills retain their previous revisions, Backplane remains disabled, and the
user Codex configuration hash matched. The previous bundle lock is preserved
byte for byte. The full direct unittest hook, existing hosted matrix,
application scope and dependency lock remain in place.
[GZ Lite 0.28.1](https://github.com/tvproductions/gzlite/releases/tag/v0.28.1)

The generic `gzlite status` command initially rejected the reviewed local
guidance in `AGENTS-gzlite.MD`. The maintainer directed completion of the
reviewed repair. The refreshed preview had the same two writes and the same
published target after the maintenance commit. The helper applied fingerprint
`053fe65e80e165bb237d738c9e9d9a7f2f9786c8ae0a113319eac50b71fc115a`,
saved the customized fragment, and restored the published fragment byte for
byte. The pinned helper then reported `configured` with zero pending files.
The Codex binding and user configuration hashes matched. The full direct
unittest hook and three-platform CI are explicit in project-owned `AGENTS.md`.
The starter's optional parallel verifier and canonical workflow are outside
this maintenance scope. The product uses its existing project-owned gate.

### Accepted 0.5.0 candidate

The maintainer accepted the 0.5.0 increment on December 19, 2026, after review
of commit `3bfda53fcde4456207d1a0e701240ef018f4631b` and manifest SHA-256
`96fcd24562bf183f91fbfa25578dce2db9a9512fbc0b1cb3fbd6c4556e6daf91`.
`release/0.5.0` and `maintenance/gzlite-0.28.1` pointed to that commit.
Product CI passed on Linux, macOS, and Windows, and docs CI passed. The
retained artifacts matched a clean rebuild byte for byte. Separate installs
of the 0.4.0 and 0.5.0 wheels matched all nine schemas and seven read results.
The candidate retrieved both 0.4.0 mutation receipts without writing source.
The native Codex app-server smoke test passed with the retained wheel.
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50546771905) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50546771880) ·
[Retained artifacts](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50546770620/artifacts/17333700559)

The wheel SHA-256 is
`0a16fb37588ef09ac27b731f03f0384fa8dc3eea15c22ca4f21641d9da7db9d0`.
The sdist SHA-256 is
`c12c2838597af074d47003a0dbba622d7c93796392f4eda4fa07bb2442493558`.
The retained artifact expires March 19, 2027. The maintainer separately
authorized publication on December 19, 2026.

### Verified 0.5.0 publication

The remote annotated tag `v0.5.0` peels to
`3bfda53fcde4456207d1a0e701240ef018f4631b`. Exact product and docs CI passed
on `main` and on the tag. The protected GitHub and PyPI jobs published the
accepted artifacts on December 19, 2026. Independent downloads from both
channels matched the wheel and source archive byte for byte. The GitHub
release manifest matched the accepted digest.
[Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50550360972) ·
[Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50550361151) ·
[Tagged product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50550360246) ·
[Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50550360849) ·
[Tagged docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50550360213) ·
[GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.5.0) ·
[PyPI](https://pypi.org/project/gz-mcp-lsp/0.5.0/)

The PyPI release API exposed the files before the simple install index did.
A retry after index propagation installed 0.5.0 and MCP SDK 2.4.0 from PyPI
in a clean, outside-checkout CPython 3.14.11 environment. With separately
installed ty 1.5.0, Codex CLI 0.179.0 app-server discovered all nine tools,
resolved the quickstart definition to `shared.py` at 0:4, returned a redacted
`SOURCE_UNAVAILABLE` error and closed cleanly at EOF. Source and user Codex
configuration hashes matched before and after the probe.

The protected GitHub Pages deployment passed. The public quickstart served
the 0.5.0 and ty 1.5.0 install pins and the landing page linked the tagged
manual. Read the Docs initially served 0.4.0 on `stable`, and the `v0.5.0`
quickstart returned HTTP 404. Starting a signed-in build of `latest` from
`eab02a42a1415835cff2653d5a376c05d77c793b` synced the new tag. Both the tagged
and stable builds used the released commit
`3bfda53fcde4456207d1a0e701240ef018f4631b`. Their public quickstarts served
the 0.5.0 and ty 1.5.0 install pins.
[Pages deployment](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/50550524945) ·
[Public quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/) ·
[Read the Docs sync build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36788340/) ·
[Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36788342/) ·
[Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36788341/)

## Patch release — 0.2.3

The published baseline is [0.2.2](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.2),
tagged at `091dae070de3152e69d07b8bfa7d53a44ed0c274`. The patch addresses
[GZ Lite verifier compatibility](https://github.com/tvproductions/gzlite/issues/30)
and applies the adopted [ty enforcement policy](https://github.com/tvproductions/gzlite/blob/8a7790edbf4817882c60cf27e09591d3f33e50b5/docs/engineering/python.md#ty-enforcement).
The scope covers development tooling and compatible typing repairs. The nine tools,
settings and saved recovery formats retain their existing contracts.

- **Completed.** The existing hook runs strict ty 1.4.0 across `src`, `tests`,
  and `tools` with zero diagnostics. Removing the isolated semantic fixture's
  empty tool table cleared the verifier's configuration check. Two inherited
  policy links now point to their original targets.
- **Local acceptance.** The four-hook gate ran 202 tests with one platform
  skip. The sdist, wheel, isolated install, 29 engineering tests, import
  contracts, C901, Lizard, and qualified cognitive checks passed. The local
  adapter recovered both an interrupted replacement and a committed decision
  produced by 0.2.2, preserving the expected bytes and modes.
- **Optional verifier.** GZ Lite 0.22.0 stops on the historical starter README.
  A disposable copy with the ten archived Markdown documents reduced to
  headings passed the link check and reached a second blocker. The verifier
  requires its own exact unittest hook. This adopter uses the project's
  existing direct unittest hook. Archive and hook compatibility require
  upstream support.
- **Final qualification.** Annotated tag `v0.2.3` resolves to
  `567c75f742d86ad39da6cd4633eeaf6d2fa8e215`. Product CI passed on Linux,
  macOS, and Windows. Docs CI and the retained artifact rehearsal also passed.
  The exact hosted wheel passed seven native Codex read calls, disabled and
  declined write controls, approved rename and edit, and four process-cleanup
  scenarios. The reviewed manifest SHA-256 is
  `f2d2b55febea90614c48c05e2a82a4a0341b4cfd420674a53689713316b88da6`.
  [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146565306)
  · [Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146565360)
  · [Candidate artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146565329/artifacts/16690077025)
- **Public delivery.** The maintainer authorized publication on December 13,
  2026. GitHub and PyPI served byte-for-byte copies of the reviewed artifacts.
  A fresh PyPI install completed the documented Codex definition query with
  the exact URI, identifier start and complete declaration. The Pages quickstart
  links to the tagged manual. The tagged, stable and latest manuals serve 0.2.3.
  [Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146831774)
  · [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.3)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.3/)
  · [Pages deployment](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49146850569)
  · [Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36616254/)
  · [Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36616253/)
  · [Latest preview build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36616319/)
- **Version and scope.** Package, lock, MCP and LSP metadata agree on `0.2.3`.
  New capabilities, native plugin changes, and starter version advancement
  were outside this patch.

## Patch release — 0.2.2

The prior published baseline was `0.2.1`, annotated tag `v0.2.1` at
`ebb2c3274c6420bff39cef48fe9c314582bc8714`. The patch corrects the
[active engineering guide](../../AGENTS-gzlite.MD), which cited missing or older
local copies of starter policies, and restores the
[documented mutation recovery guarantee](../configuration.md#mutation-requests)
when a crash interrupts receipt or lockout recording or when persisting the
commit decision fails. The guide ships in the source archive.

- **Scope.** Resolve the guide's starter policy references at the GZ Lite
  revision in `.gzlite/bundle.lock.json`. Preserve durable rollback outcomes
  across restarts and distinguish commit journal failures from post-commit
  receipt failures using the existing journal and receipt formats. Keep the
  existing product policies, dependency pins and public contracts.
  [GZ Lite #30](https://github.com/tvproductions/gzlite/issues/30) tracks optional
  verifier compatibility. Strict ty profile adoption remains separate.
- **Local acceptance.** All 42 policy links resolve, and the source archive
  contains the repaired guide. The three crash cases reproduced before the fix
  and passed afterward. Both journal failure cases reproduced before the fix
  and passed afterward, and the receipt-only control passed. All four hooks
  passed, with 202 tests and one platform skip in the unittest hook. The build,
  isolated wheel installation, C901, Lizard and qualified cognitive checks
  passed with managed Python 3.14.11 and uv 0.13.15.
- **Final qualification.** Annotated tag `v0.2.2` points to
  `091dae070de3152e69d07b8bfa7d53a44ed0c274`. The three-platform product CI,
  docs CI and artifact rehearsal passed for this commit. The exact hosted
  wheel passed the native Codex read, approved and declined mutation, and
  shutdown probes. All four import contracts and 29 engineering utility
  tests passed. The accepted manifest SHA-256 was
  `3a2243ced3caedc2a4c9dffbbe9a6f3c8ad9457e8e99488bb31c8b46201af33f`.
  [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142553129)
  · [Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142553193)
  · [Candidate artifact](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142575489/artifacts/16688212171)
- **Published delivery.** The maintainer authorized integration and
  publication on December 13, 2026. The GitHub and PyPI downloads matched
  the qualified files byte for byte. A fresh PyPI install passed the Codex
  definition query with the exact URI, identifier start and full declaration.
  GitHub Pages and the tagged and stable manuals serve 0.2.2. The Read the Docs
  `latest` preview was rebuilt from `main` at `1373e70` and its public quickstart
  also installs 0.2.2.
  [Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49142856174)
  · [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.2)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.2/)
  · [Pages run](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49143059441)
  · [Tagged manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36615672/)
  · [Stable manual build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36615671/)
  · [Latest preview build](https://app.readthedocs.org/projects/gz-mcp-lsp/builds/36615778/)

## Patch release — 0.2.1

The patch starts from `0.2.0`, annotated tag `v0.2.0` at
`f1cc226d78d672c5bc79cb2e5484e7a8add0a63f`. The PyPI project description
embedded in that release still calls it an unpublished candidate. This patch
corrects the published install instructions under
[R1 and R5](../superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md#requirements-and-backlog).
PyPI populates a version's description on its first upload.
[PyPI upload documentation](https://docs.pypi.org/api/upload/)

- **Scope.** Package the corrected README, align package, lock, MCP and LSP
  version mirrors, and point the release quickstart to the patch. Runtime
  behavior, configuration, and dependency pins retain 0.2.0 compatibility.
  New capabilities and dependency upgrades are outside this patch.
- **Acceptance.** Inspect the wheel and sdist description metadata and verify
  they contain the public install instructions. Run the repository gate and
  strict docs builds. Qualify the retained artifacts from the exact candidate,
  verify hosted CI, then check the public package description, download
  digests, registry-installed Codex query and matching docs after publication.
- **Published.** Annotated tag `v0.2.1` points to
  `ebb2c3274c6420bff39cef48fe9c314582bc8714`. Product and documentation CI
  passed for that commit. The retained wheel and source archive both contain
  the corrected README. The installed wheel passed the Codex quickstart, and
  comparison to 0.2.0 found two runtime version literals as the only changes in
  the installed package sources. The dependency lock changed the project
  version alone.
  [Product CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135785799)
  · [Docs CI](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135785750)
  · [Candidate rehearsal](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135785331)
- **Public delivery.** GitHub and PyPI downloads matched the qualified files.
  The public PyPI project page and API show the corrected description.
  A fresh PyPI install on macOS arm64 passed the Codex definition query with
  CPython 3.14.11, Codex CLI 0.177.4 and separately provisioned ty 1.4.0. It
  resolved the exact `shared.py` URI, identifier start 0:4 and full declaration.
  Pages deployment 8515849478 serves the patch quickstart, and Read the Docs
  builds 36614666 and 36614665 serve the tagged and stable manuals.
  [Promotion](https://github.com/tvproductions/gz-mcp-lsp/actions/runs/49135988414)
  · [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.1)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.1/)
  · [Pages quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/)
  · [Tagged manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.1/)
  · [Stable manual](https://gz-mcp-lsp.readthedocs.io/en/stable/)

## Released — 0.2.0

On November 14 the maintainer requested readiness work for PyPI, GitHub Releases,
GitHub Pages and Read the Docs, with a target of at least 0.2.0. On December 13
the maintainer accepted GitHub Pages for discovery and quickstart and Read the Docs
for the canonical versioned manual and approved the written design for
implementation planning. The [release-readiness design](../superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md)
records the requirements and ordered backlog. The [implementation plan](../superpowers/plans/2026-12-13-pre-1.0-release-readiness.md)
tracks implementation and qualification. The maintainer authorized integrating
the release work and GZ Lite refresh through one PR, followed by a read-only
artifact rehearsal on the merged commit. The [release candidate handoff](../handoffs/2026-12-13-release-candidate.md)
records the preparation and closeout.

- **Published baseline and version.** The prior published baseline was empty.
  The new package and documentation delivery requirements set the pre-1.0
  minor target at `0.2.0`. Package, lock, MCP and LSP metadata agree with the
  published version and [changelog](../../CHANGELOG.md#020--2026-12-13).
- **Included and completed.** T0–T11 implemented the nine-tool adapter. Outside-checkout
  builds, installed behavior, native-host receipts and the qualified cognitive check
  establish the development baseline. Consumer packaging and onboarding (R1) and
  documentation builds (R2) passed their branch checks. The candidate and promotion
  workflows are implemented.
- **Candidate qualification.** The R3 artifact rehearsal, exact-commit hosted
  checks, exact-artifact Codex checks, and strict G5 passed for `f1cc226`.
  The maintainer accepted that exact commit for T13.
  [Qualification evidence](#exact-candidate-and-artifact-rehearsal)
- **Delivery acceptance.** Both registries serve the reviewed files. The Pages
  quickstart, tagged manual and stable manual are live. A fresh PyPI install
  with separately provisioned ty passed the published Codex definition query.
- **Compatibility and exclusions.** Preserve all nine tool contracts, runtime
  settings, mutation safeguards and platform boundaries. Extra tools, a hosted
  runtime, another language server, Backplane adoption, custom domains and
  nonessential CLI enhancements belong outside this release.
- **Publication.** The maintainer authorized publication of the accepted
  `f1cc226` artifact set. Annotated tag `v0.2.0` and the first public release
  went live on December 13, 2026.
  [GitHub release](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.0)
  · [PyPI](https://pypi.org/project/gz-mcp-lsp/0.2.0/)
  · [Pages quickstart](https://tvproductions.github.io/gz-mcp-lsp/quickstart/)
  · [Versioned manual](https://gz-mcp-lsp.readthedocs.io/en/v0.2.0/)

`gz-mindload` 0.1.1 passed independent qualification. The remediation reduced the
number of functions above the cognitive ceiling from 19 to zero.
See the [cognitive measurement receipt](../evidence/2026-12-06-cognitive-baseline.md).

The [December 7 dependency maintenance](../evidence/2026-12-07-dependency-update.md)
and [December 13 refresh](../evidence/2026-12-13-dependency-update.md)
retain the same nine-tool scope. The December 13 documentation cleanup
clarifies product planning authority and archives inherited starter records.

### Local 0.2.0 onboarding proof

A wheel installed outside the checkout in a fresh managed Python 3.14.10
environment passed a read-only native Codex CLI 0.177.4 query with ty 1.2.0
(`540d14e83`) on macOS arm64. The public synthetic workspace path contained a
space. Codex called `definition` once at `package_a/__init__.py` position 2:9
and returned `run_shared_cli` with the full expected declaration and identifier
start 0:4 in `shared_runtime/__init__.py`. A separate handshake with the same
installed wheel reported MCP server and LSP client version `0.2.0`.

The source archive guard regression failed before the fix and passed with the
CLI source requirement. The routine hooks, sdist-to-wheel build and isolated
import check passed. The local Codex query verified onboarding before the
candidate and public install checks recorded above.

### Documentation build proof

The locked MkDocs 1.6.1 builds passed in strict mode on managed Python 3.14.10.
A loopback check loaded the shared quickstart and its CSS under both the Pages
project prefix and a tagged manual prefix. The manual contains the nine-tool
reference and the Pages preview links to the matching manual version. The
release delivery checks verified both public hosts.

### Release workflow preparation

The maintainer approved [ADR-0001 edition 001](../decisions/ADR-0001-001-release-artifact-provenance.md)
for one verified artifact set. The branch has a read-only candidate workflow
and a separate promotion workflow. Promotion checks the candidate run, exact
commit CI, annotated tag, approved manifest and file digests before either
channel can upload. Each publishing job uses its own protected environment.

Actionlint 1.7.12 and seven offline manifest tests passed. The tests cover the
unchanged artifact set, commit and tag mismatches, a substituted manifest,
changed or extra files, and partial publication with matching or conflicting
digests. The local review corrected artifact staging, protected-branch and exact
push-CI checks, and recovery of a matching interrupted draft. An offline GitHub
rehearsal resumed the same draft ID and refused a conflicting digest before an
upload. The hosted candidate workflow downloads and verifies its own handoff
with read permissions. The delivery checks above verified hosted promotion.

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

The standalone refresh passed the local four-hook gate, sdist-to-wheel build,
and isolated distribution check with managed CPython 3.14.10 and uv 0.13.15 at
development version 0.1.0. That checkpoint included 189 tests with one platform
skip and 29 separately run engineering utility tests. The combined candidate
uses the 0.2.0 metadata and passed its own verification.

## Historical initial development scope: 0.1.0

The following retains the earlier first-release decision; the direction above
supersedes its version target and cognitive-only continuation boundary.

On November 11, GitHub lists no published releases and Git has no tags. The
pending first-release target remains **0.1.0**, matching package metadata and
runtime output. Its governing scope is the approved
[reference-parity specification](../superpowers/specs/2026-10-28-semantic-navigation-design.md)
and [T0–T13 plan](../superpowers/plans/2026-10-28-reference-parity.md).
The original finite outcome is nine accepted tools, bounded mutation safety, installed
Codex interoperability, engineering acceptance and a deliberate stop.

T0–T11 implementation and historical host proof are included completed work;
the November 11 dependency/template reconciliation and November 13 dependency
refresh maintain that same scope.
T12 engineering measurements and changed-input native proof are recorded in the
[November 11 receipt](../evidence/2026-11-11-engineering-acceptance.md). Required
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

Cognitive qualification and gz-skills reconciliation passed for the released
milestone. A second language server and further framework expansion remain
outside the approved scope.
