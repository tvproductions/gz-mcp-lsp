# 0.2.0 release qualification and delivery, December 13, 2026

The technical candidate checks passed for
`f1cc226d78d672c5bc79cb2e5484e7a8add0a63f`, including strict G5 in the approved
platform scope. The maintainer accepted that commit for T13 and authorized
publication. On December 13, the first release went live as `v0.2.0`. The
public package bytes, documentation builds and clean PyPI installation passed
the delivery checks below. [Release scope](../../ROADMAP.md)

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
