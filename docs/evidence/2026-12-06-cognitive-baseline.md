# Qualified cognitive baseline and remediation, December 6, 2026

The first remediation batch starts from the dependency maintenance save point
`7f90fded0325b39976dd72e5823395879d78f1b7`. The locked scorer is the MIT-licensed
`gz-mindload` 0.1.1 release at `911889b7d4be8e098dc2c159bcf3968782656b71`.
Its source SHA-256 is
`f1efe1db9215d6153a3afe91f5b095db790d9746126587da24f2aeeb31ad5380`.
The uv lock adds one hygiene dependency and reuses the existing Pydantic selection.
[Upstream release](https://github.com/tvproductions/gz-mindload/releases/tag/v0.1.1)

The locked engine passed all 42 independent CPython 3.14.10 fixtures. The corpus
commands in [cognitive integration](../engineering/cognitive-integration.md)
measured `src`, `tests` and `tools` across 72 files, with zero source or discovery
errors. The first two runs exited 1 for ceiling violations. The final run exited 0.

| Measure | Baseline | First batch | Complete remediation |
| --- | ---: | ---: | ---: |
| Scored functions | 595 | 598 | 624 |
| Functions above 15 | 19 | 18 | 0 |
| Highest score | 39 | 39 | 15 |
| `_ast_candidates` | 32 | 7 | 7 |

The refactor separates the line filter, decorated definition ranges and
assignment target traversal. The new helper scores are 3, 1 and 7, respectively.
The after-run found no new violations. A differential check matched 966 public
`declaration` results against the saved original implementation, including
decorators, assignment targets, incomplete syntax, UTF-16 offsets and LF, CRLF
and CR input. The regular suite exercises the MCP definition path with real ty.

The second batch addressed 15 production functions, two test support functions
and one distribution verifier function. Review checked request validation order,
workspace scan lifetime, and the transaction journal and recovery sequence. The
final run also passed C901, Lizard (674 functions, maximum 20), all four Import
Linter contracts and deptry. Differential checks matched 5,754 valid and invalid
protocol inputs against the original implementation. The four routine hooks,
source-independent build and isolated distribution verification passed locally
on macOS arm64. Unittest ran 189 tests with one platform skip, and the separate
engineering suite passed 29. The coverage run reported 84% combined line and
branch coverage for the parent process. Bandit reported zero medium or high
findings. The cognitive check remains outside routine CI.
Final engineering acceptance reconciliation and T13 remain pending.

There is no published gz-mcp-lsp baseline. Package, lock and runtime versions
remain at 0.1.0. This maintenance preserves the existing tool contracts, and
the [roadmap](../../ROADMAP.md) still targets at least 0.2.0 for consumability.
