# gz-mcp-lsp 1.0 product requirements

**Proposed, 2026-12-15.** The maintainer endorsed the ten discovery decisions. This PRD and its proposed acceptance rules require formal approval before implementation planning.

## Product outcome

A developer using Codex can find Python declarations, references, types, symbols, implementations and diagnostics in the saved workspace, then review and apply a bounded source transformation on a qualified write platform. A consumer can distinguish a precise result, an empty result, a stale observation, and a failed operation using the installed MCP interface. An operator can tell which bytes committed, which were restored and when to intervene after an interrupted write.

The published baseline is [0.2.4](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4) at `b959bbec2f81b5ce146234fb4f8d3436331cb07d`. Proposed **1.0.0** establishes the first stable CLI, settings, MCP schema and behavioral contract, plus reproducible qualification of that contract. Existing package, lock, MCP and LSP runtime metadata agree on 0.2.4. This draft selects a proposed major outcome under the [versioning policy](../../../AGENTS.md#release-planning-and-version-advancement). The [roadmap](../../../ROADMAP.md) owns its release scope.

The [independent appraisal](../../discovery/2026-12-14-1.0-product-discovery-appraisal.md) supplies scope and rationale. The [approved architectural specification](../../superpowers/specs/2026-10-28-semantic-navigation-design.md), [reference-parity assessment](../../discovery/reference-parity.md) and [acceptance matrix](../../discovery/acceptance-matrix.md) retain their implementation and historical roles. The [public contract](public-contract.md) is normative when this PRD is approved. The [traceability matrix](traceability.md) retains every appraisal criterion, scenario, verification obligation, gate and decision. The [gap assessment](evidence-gaps.md) records the observed baseline and open qualification work.

## Stakeholders and responsibilities

| Stakeholder | Responsibility and observable boundary |
| --- | --- |
| Developer and operator | Provision the adapter, ty and compatible dependency environment. Save intended source. Choose a single workspace and, for writes, explicit writable roots and private same-filesystem state. Keep other writers idle during mutation and recovery. Review the exact preview and approve the corresponding apply using the host. |
| Codex and other MCP consumers | Discover the installed catalog, identify the intended file URI and identifier position, invoke tools and use results. The native Codex host owns its consent policy, per-tool approval and host timeout. The adapter consumes tool arguments under independent operator authority. Only the named Codex profile earns a host interoperability claim. |
| gz-mcp-lsp | Own the installed CLI, MCP translation via the official SDK, semantic result validation, saved-generation admission, local child lifetime and bounded errors. Enforce operator scope, preview identity, write/recovery admission, and truthful transaction outcomes. |
| Astral ty | Own the semantic analysis, negotiated capabilities and proposed rename WorkspaceEdit. The adapter preserves the supported semantic projection and attaches validated saved-source context. |
| Maintainer and release reviewer | Approve the PRD, supported profiles and applicability before qualification. Verify independent fixture expectations, exact candidate evidence and compatibility. Accept the product explicitly before separately authorizing publication. |

## Requirements and acceptance

The applicable rows below and all associated scenarios in the [matrix](traceability.md) must pass. “Shall” establishes a release requirement. Verification thresholds proposed here become binding on PRD approval. Profiles with application-specific cases are listed in the contract.

### Interface and semantic behavior

- **AC-01.** Preserve equivalent meaning for all documented valid 0.2.4 requests and settings, including the documented same-tool preview/apply workflow and safe recovery. Record any incompatible exception and explicit maintainer approval before stabilization. The stable catalog shall contain exactly the nine named tools and advertise the accepted preview and apply branches for both mutation tools. Each tool's actual results shall satisfy the public contract, including when the SDK advertises a generic output object. V1 shall verify both tagged branches and their use by schema-driven consumers.
- **AC-02 through AC-10.** Deliver each tool at its actual installed MCP boundary with the inputs, outputs and semantics in the contract. Qualify independent positive and applicable negative controls for each, including precise position, ambiguity, complete authorized definition source, diagnostic repair, real hover variants, hierarchy, capability absence and exact approved mutations. Empty, unavailable and unsupported cases shall be distinguishable.
- **AC-09 rename preview.** Each target file in a successful rename preview shall report ty's requested `document_version` as an integer when supplied, or null for an unversioned edit. This is distinct from saved snapshot provenance. V2 shall verify both version forms and the rejection of a mismatched supplied version. See the [1.0-01 decision](maintainer-review.md#decisions-for-formal-review).
- **AC-11.** Pass 100% of the required direct-ty/installed-MCP comparisons. Exercise definition, references with both declaration flags, diagnostics, hover, both symbol operations, implementations and rename preview on matched saved bytes, workspace, dependency environment, ty version and client capability/encoding inputs. Use isolated direct and MCP sessions so each adapter instance retains one live child.
- **AC-12.** Pass 100% of independently authored expected-location/range, diagnostic, hover, hierarchy, symbol and byte assertions. Assert rename and edit apply against independent byte, mode and transaction outcomes. A raw ty response shall never be the sole oracle.
- **AC-13.** Demonstrate the comparator rejects each intentionally wrong identifier position, changed span, missing reference, added duplicate and substituted result. Preserve collection cardinality and multiplicity. Normalize only documented representation and ordering differences. Keep the upstream range/provenance and any separately derived source range distinguishable. Compare resolved diagnostics to the correct full/unchanged semantics and rename to normalized edits, target versions and annotations.

### Native Codex and controlled tasks

- **AC-14 and AC-15.** On all three read platforms, a fresh native Codex session shall launch the exact installed candidate wheel over stdio, discover nine tools and call all seven read tools against real ty. Assert returned semantic values independently of the host's prose. Exercise unsupported write admission on Windows at the installed boundary and disabled calls on every native host.
- **AC-16 and AC-17.** On each qualified platform run three fresh native sessions for each of four controlled tasks. The tasks exercise definition, references, ambiguous symbol discovery with exact target selection, and type or diagnostic inspection. Give natural-language intent and public source, leave out coordinates and prebuilt tool arguments, include a decoy and require actual tool use. Assert both the chosen identifier URI/offset where relevant and the actual answer against independent expected values. All 12 trials per platform shall pass (36 total). Record the exact prompt, tool arguments/results, answer, host/model identity, settings and reviewer mode. Retain every scored trial. This qualifies the recorded task profile. General agent effectiveness and future stochastic behavior lie outside the product guarantee.
- **AC-18 and AC-19.** In native Linux and macOS sessions, exercise host denial and explicit approval using the qualified reviewer flow. Verify the exact before/after byte and mode maps for both tools, with no source changes during preview or after denial. Record whether the approval events came from a programmatic reviewer or an operator.
- **AC-20.** In each native platform profile exercise host timeout, ty exit, adapter exit and host/stdio EOF. Within the declared teardown window show no observed orphan and no unexpected source changes in non-writing cases. If a write entered commit, qualify its durable outcome under AC-32 and M-13 through M-15. Record process identities and termination observations instead of inferring cleanup from exit of the host.

### Saved-workspace freshness

- **AC-21.** Qualify F-01 through F-11 on each supported read platform. F-09 uses an actual adapter commit on Linux and macOS and a separately reported saved external change plus zero-mutation control on Windows. Each success shall describe the last reconciled observation of the relevant saved generation. If observed changes invalidate a pending result, discard it and return the typed stale outcome. Reject unreconcilable scopes. Use deterministic barriers for race fixtures and 20 recorded repetitions of the race suite per platform. Require zero invalidated successes, leaked waiters or child overlap.
- **AC-22.** Establish readiness from protocol and validated workspace conditions. Profile the readiness paths and inspect the candidate for arbitrary readiness sleeps.
- **AC-23.** At most one live ty child per adapter instance, including startup failure, recovery from an invalidated generation and shutdown. Capture the old child exit before replacement admission.

### Typed failures, limits and lifecycle

- **AC-24 through AC-29.** Cover every emitted domain code with a deterministic boundary fixture, check the typed envelope and MCP error indication, distinguish empty success, reject over-budget results whole, exercise the retryability rules and prohibit automatic mutation replay. Default failures and logs shall omit private source, raw tracebacks, ty error text and unrelated paths. Preserve authorized source and useful external target metadata on documented successful results.
- **AC-34.** Exercise an admitted case at each enforceable ceiling and a rejection one unit beyond it where the unit is discrete. For timers and expiry use deterministic before/after controls. Isolate limits or raise other ceilings in the fixture so each test demonstrates the intended bound. Cover every setting and the additional enforced bounds listed in the contract.
- **AC-35 through AC-38.** Verify timeout and cancellation release bounded waiters and ignore late replies, EOF/death ends affected waits, startup failure reaps the child, and read/commit admission and ownership stay bounded. A started commit retains ownership until it has a durable outcome or requires recovery. OS filesystem stalls and teardown timing observations shall be recorded separately from protocol deadlines.
- **AC-39.** Verify a preprovisioned installed adapter opens no network listener, fetches no dependency, and performs no request-time installation or automatic download. Inspect startup and request behavior using the pinned ty profile and an offline synthetic fixture.

### Write safety and recovery

- **AC-30.** Pass M-01 through M-17 on each supported write platform. Exercise operator disablement, host denial, immutable preview, authority, generation, filesystem identity, bytes/modes, failure and crash transitions, replay, synchronization and quota.
- **AC-31.** Require zero unexpected source byte changes in every negative control. Assert complete file-set and byte/mode maps, including decoys and external-writer changes that must survive.
- **AC-32.** For every injected interruption, return or durably recover a truthful committed, no-op, verified rollback or recovery-required outcome. A lost response stays uncertain to the caller until receipt lookup or recovery. Recovery lockout shall prevent new mutation admission. Review can use the substate receipts. Neither ambiguous durability nor partial restoration qualifies as verified rollback.
- **AC-33.** With recovery artifacts present, disabled startup shall never restore source. Windows enabled startup shall reject before restoration. Run both controls on their applicable platform profiles.

### Compatibility and operating profile

- Compare the documented 0.2.4 consumer corpus against the published wheel and exact candidate. Include valid JSON examples, all nine tools, coordinate semantics, both mutation tools, source status, envelopes, approval annotations and safe upgrade recovery. Use 0.2.4-generated interrupted/committed receipts and journals as the upgrade oracle. Retained committed decisions shall never replay. Corrupt/conflicting/unsupported state shall fail closed. Expired in-memory previews require a fresh review. The private storage format remains implementation-owned.
- Qualify Linux x86_64, macOS arm64 and Windows x86_64 for reads and native Codex. Qualify Linux x86_64 and macOS arm64 for writes and recovery on recorded durable local volumes. Preserve Windows read-only behavior. Record exact OS/architecture, filesystem/mount, managed Python, runtime dependency lock, ty, Codex host and artifact identity. The reference versions are CPython 3.14.11, MCP SDK 2.3.0, ty 1.4.0 and Codex CLI 0.177.4. Treat a changed dependency, host or platform as a new qualification input.
- Characterize installed operation at approximately 100 files/1 MiB, 1,000/8 MiB, 5,000/32 MiB and just within 10,000/64 MiB of tracked saved source. Measure cold initialization, first and warm calls, changed-workspace calls, concurrency and teardown. Record 30 warm samples per representative operation and profile, plus median, p95, max, peak memory, timeouts and process count. Include all seven reads and preview on the write profiles, recording commit/recovery observations on disposable copies. Record machine configuration, workload/response sizes, repetitions and failures. Capacity is a bound. The measurements establish an operating profile without a universal latency SLO.

## Product gates

| Gate | Pass condition | Verification |
| --- | --- | --- |
| PRD-G01 | Supported CLI, settings, tools, coordinates, advertised schemas, outputs and annotations agree with the stable contract. | V1 census and exact candidate contract cases. |
| PRD-G02 | All paired semantic projections, independent expected results and negative comparator controls pass. | V2 paired ty and installed MCP. |
| PRD-G03 | All applicable freshness cases pass with no invalidated success, readiness guess or overlapping child. | V5 barriers, platform runs and process observations. |
| PRD-G04 | Domain failures, transaction outcomes, cancellation boundaries and redaction are verifiable and distinct from empty success. | V1, V5 and V6 failure/limit and lifecycle controls. |
| PRD-G05 | Mutations and recovery meet the bounded authority, byte, mode and durable outcome guarantees. | V6 both write platforms and V4 native approvals. |
| PRD-G06 | Native interoperability and controlled task integration pass on each named platform. | V3 and V4. |
| PRD-G07 | Platform capabilities and exclusions match installed and native observations. Every skip is inventoried and justified. | V4 through V6 and V8. |
| PRD-G08 | Documented 0.2.4 workflows and safe state upgrade satisfy compatibility, with any deliberate exception approved in advance. | V6 and V7. |
| PRD-G09 | Existing engineering G5 and delivery checks, including cross-platform and docs CI, exact-artifact provenance and clean installation, pass on the candidate. | V8 plus E1 through E5 and ADR-0001. |
| PRD-G10 | The maintainer explicitly accepts the identified candidate against this approved PRD and its applicable gates. | PRD approval record, gate dispositions and exact candidate/artifact decision. |

Use `PASS`, `FAIL`, `NOT RUN`, `UNKNOWN`, and `NOT APPLICABLE`. Establish applicability before execution. Required skips, stale results, failures and unknowns block acceptance. A historical pass can establish precedent or provide a fixture, method or comparison baseline. Rerun candidate-sensitive checks on the exact source and installation. Record commit, artifact digests, lock and fixture identity, command or native session, platform, executable/runtime versions, expected and actual results, exit status, skips and redacted observations. An aggregate score cannot compensate for a failed semantic or safety criterion.

Retain the four-hook gate (Ruff check, Ruff format, strict ty, unittest), locked sync, source-independent sdist-to-wheel build, installed distribution checks, trusted/reviewed dependency graph and license evidence, and the existing on-demand analyses and ceilings. Retain C901 20, qualified cognitive 15, and Lizard 20 at function, module and overall levels. Preserve the separated discovery, effective configuration, Python, and product conclusions and the existing G5/T13 evidence. Protect candidate identity through promotion of the same artifact set under [ADR-0001](../../decisions/ADR-0001-001-release-artifact-provenance.md). Validate strict manual and Pages builds before product acceptance. Verify promoted bytes in both registries and perform a clean registry-installed smoke and tagged/stable docs checks only after separately authorized publication.

## Exclusions and approval boundary

First stable scope is the nine-tool local Python adapter. It excludes another language server, new MCP tools, code actions, execute-command or arbitrary shell, generic filesystem operations, generalized LSP framework, native Windows writes, remote transport, hosted or multi-tenant runtime, unsaved overlays, background indexing, request-time installation, unqualified hosts, general agent effectiveness, cross-file atomicity, hostile external-writer safety and automatic conflict resolution. WSL is a separate launch boundary. Windows-mounted filesystem writes require distinct qualification. Starter maintenance, the mutable Read the Docs preview, gzkit/gzfactory integration and Backplane adoption remain separate.

Approve this PRD and its identified contract decisions before implementation planning. Candidate acceptance and release publication each require their own later authorization. See the [maintainer review](maintainer-review.md).
