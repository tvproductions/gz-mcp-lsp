# Roadmap

## Proposed 1.0.0 stable contract

Published baseline: [0.2.4](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4)
at `b959bbec2f81b5ce146234fb4f8d3436331cb07d`. The [proposed 1.0 PRD](docs/requirements/1.0/prd.md)
governs the pending major outcome for review. The maintainer endorsed the
[discovery appraisal](docs/discovery/2026-12-14-1.0-product-discovery-appraisal.md)
and its ten scope decisions. Formal PRD approval is pending. Package, lock,
MCP and LSP metadata still agree on 0.2.4.

Stabilize the existing nine-tool CLI/MCP interface, saved-workspace freshness,
typed failures and safe recovery. Preserve documented 0.2.4 workflows.
Qualify Linux x86_64, macOS arm64 and Windows x86_64 reads in native Codex,
with guarded writes on the qualified Linux and macOS profiles. The shipped
adapter and its 0.2.4 evidence form the baseline. Remaining work includes
three proposed contract corrections, paired semantic equivalence, controlled
native Codex trials, resource and freshness qualification, and compatibility
and recovery verification on the exact candidate. The PRD's ten product
gates and existing engineering gates govern acceptance. See the
[maintainer review](docs/requirements/1.0/maintainer-review.md) and
[traceability matrix](docs/requirements/1.0/traceability.md).

New tools, other language servers, remote transport, native Windows writes
and unsaved editor overlays are outside this scope. Starter maintenance and
the mutable documentation preview remain separate. See the [handoff](docs/handoff.md)
for the next decision. No 1.0 candidate has been accepted or published.

## Separate maintenance

Revisit optional GZ Lite verifier adoption when it can validate the project's
direct unittest hook. Reassess Backplane when project-scoped readiness evidence
and an explicit adoption decision are available.
[Verifier context](docs/handoff.md#resume-point)
