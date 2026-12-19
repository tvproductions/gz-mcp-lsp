# Roadmap

## Minor releases toward 1.0.0

Published baseline: [0.2.4](https://github.com/tvproductions/gz-mcp-lsp/releases/tag/v0.2.4)
at `b959bbec2f81b5ce146234fb4f8d3436331cb07d`.

**Next minor, 0.3.0.** Ship the installed mutation request schemas and expose
ty's requested document version on rename previews. This bundle includes the
approved schema and rename preview choices in `1.0-01` and work in
`1.0-04` through `1.0-06`. The additive rename result field makes this a minor
release under the 0.x policy. Documented requests, settings, and recovery
formats remain compatible. No migration is required.

The local `release/0.3.0` branch starts at `b538ed5`, after the installed
contract checks. The package, lock, MCP and LSP versions target 0.3.0. The
local gate, source-independent build, isolated installation and docs builds
passed on `4c32c69`. [Local status](docs/handoff.md#resume-point)

### Qualify and release 0.3.0

1. Complete the [selected dependency and toolchain maintenance](docs/evidence/2026-12-13-release-qualification.md#december-19-maintenance-scope)
   in a separately reviewed change. Finish the GZ Lite layout and declaration
   checks and reconcile the Codex configuration before strict acceptance.
   Review the full candidate diff and its versioned install examples against
   the published baseline.
2. Identify the exact commit and rehearse delivery. Retain the wheel, sdist and
   manifest with their digests. Check that the artifacts install outside the
   source checkout and that both strict docs builds pass.
3. Qualify that candidate. Require engineering checks and exact-commit CI
   on Linux, macOS and Windows. Compare the published and candidate wheels
   for the affected workflows. Exercise installed schema discovery, supplied
   and absent rename preview versions, and the applicable native Codex smoke.
4. Record the gate results and obtain explicit acceptance of the identified
   candidate. Publication requires a separate authorization.
5. Promote the reviewed artifacts, verify registry hashes, a clean
   registry install and published docs, then record verified shipment.
   Use that release as the baseline for the next version decision.

[Release evidence](docs/evidence/2026-12-13-release-qualification.md#030-candidate-scope) ·
[Artifact provenance](docs/decisions/ADR-0001-001-release-artifact-provenance.md)

**Following minor.** Package originating-tool apply and receipt lookup with
verified legacy recovery. The starting estimate is 0.4.0 if 0.3.0 publishes
first. The new authority rule changes which tools can apply live previews
and retrieve new receipts. Include `1.0-22`, `1.0-27` and the affected
upgrade checks in `1.0-28`. Qualify the changed preflight and restart paths
with the applicable cases in `1.0-23` through `1.0-26`, then replay
documented same-tool workflows under `1.0-30`. Require published-wheel
replay on macOS and Linux, valid same-tool retries, zero writes on denied
calls or receipt lookups, and the existing release gates. Recheck the
published baseline and complete scope when selecting that release.

### Planned minors after the write-authority slice

Each minor below adds a documented behavior or support commitment on the way
to 1.0.0. The versions describe the expected sequence if each bundle ships
in this order. Derive the pending version from the actual published baseline
and selected scope when each bundle is picked up.

| Expected version | User-facing commitment | Release completion check |
| --- | --- | --- |
| 0.5.0 | Clients can handle a documented set of domain errors, contextual retryability and transaction outcomes. | Check all 15 domain codes at the tool boundary, including redaction and the distinctions among empty success, cancellation, rollback and a committed write with failed semantic refresh. Publish the error and recovery reference. [`1.0-07`](#stabilize-the-installed-interface) |
| 0.6.0 | Installed semantic results preserve the documented ty projections on the qualified profile, including exact locations, diagnostic report semantics, symbol hierarchy and rename previews. | Match direct ty and independently authored expectations for all seven reads and rename preview. Show that the comparator rejects each of the five deliberate mismatches. [`1.0-08`–`1.0-13`](#compare-installed-mcp-with-direct-ty) |
| 0.7.0 | Publish the saved-workspace freshness and process lifecycle guarantees, enforced resource limits, and measured operating profiles. | Pass the applicable freshness scenarios, 20 race repetitions per platform, boundary controls, teardown and offline checks, and record the approved workload measurements. [`1.0-14`–`1.0-21`](#qualify-freshness-concurrency-and-limits) |
| 0.8.0 | Publish native Codex support for the qualified Linux, macOS and Windows profiles, including guarded writes on Linux and macOS and read-only operation on Windows. | Verify native discovery and reads, run 12 controlled sessions per platform, and check approval, denial and cleanup on the applicable profiles against the exact installed release candidate. [`1.0-31`–`1.0-35`](#qualify-native-codex) |

Qualify each selected bundle on its exact candidate using the existing
release gates. Carry the original 0.2.4 compatibility and recovery corpus
into the stable release checks alongside the then-published baseline.

The 0.2.5 maintenance proposal is superseded for release sequencing. Its
stash remains available as evidence for the maintenance selected for 0.3.0.

## 1.0.0 stable contract

The [approved 1.0 PRD](docs/requirements/1.0/prd.md)
governs the first stable release. The maintainer endorsed the
[discovery appraisal](docs/discovery/2026-12-14-1.0-product-discovery-appraisal.md)
and its ten scope decisions. The maintainer approved the PRD and appendices on
December 16, 2026. The `implementation/1.0-stable-contract` branch targets
1.0.0. The minor releases carry selected changes forward into that outcome.

Stabilize the existing nine-tool CLI/MCP interface, saved-workspace freshness,
typed failures and safe recovery. Preserve documented 0.2.4 workflows.
Qualify Linux x86_64, macOS arm64 and Windows x86_64 reads in native Codex,
with guarded writes on the qualified Linux and macOS profiles. The shipped
adapter and its 0.2.4 evidence form the baseline. The PRD's ten product gates
and existing engineering gates govern acceptance.

### 1.0 backlog

The [implementation plan](docs/superpowers/plans/2026-12-16-stable-contract.md) carries the approved scope
through qualification and release. References V1–V8 identify the verification
obligations in the [traceability matrix](docs/requirements/1.0/traceability.md#verification-obligations-v1-through-v8).

| Work item | Complete when | Reference |
| --- | --- | --- |
| Approve the 1.0 contract | **Complete.** The maintainer approved the PRD including all three decisions. | [Decisions for formal review](docs/requirements/1.0/maintainer-review.md#decisions-for-formal-review) |
| Stabilize the nine-tool interface | Advertised mutation schemas agree with accepted inputs. The approved rename preview contract is in place, and installed tools pass the schema, settings, error and receipt checks. | V1, V2 |
| Prove semantic equivalence | All required comparisons between direct ty and installed MCP pass for the seven read tools and rename preview. Independent fixture expectations pass, and the comparator rejects all five deliberate mismatches. | V2 |
| Qualify freshness, concurrency and limits | All 11 saved-workspace scenarios pass where applicable on Linux, macOS and Windows. Race repetitions show zero stale successes, leaked waiters or overlapping ty processes. Bounds and operating measurements are recorded. | V5 |
| Prove guarded writes and upgrade recovery | Linux and macOS pass all applicable mutation scenarios on their qualified filesystems. Live previews are bound to their originating tool, and recovery handles state created by 0.2.4 without repeating a committed write. | V6 |
| Verify documented 0.2.4 workflows | Side-by-side runs of the 0.2.4 wheel and the 1.0 candidate demonstrate equivalent behavior for all documented requests and settings, subject to any explicitly approved compatibility exceptions. | V7 |
| Qualify native Codex on three platforms | Fresh native Codex discovers the installed adapter and exercises all seven read tools on Linux, macOS and Windows. The approved controlled trials and lifecycle cases pass. Native approval and denial checks cover both write platforms, with write denial on Windows. | V3, V4 |
| Qualify and accept the exact candidate | One identified commit and artifact set passes the engineering and product gates, and the maintainer explicitly accepts it. After separate publication authorization, promote and verify those same artifacts. | V8, [product gates](docs/requirements/1.0/prd.md#product-gates) |

See the [proposed agent turns](#proposed-agent-turns) for the units of work and
their completion checks.

New tools, other language servers, remote transport, native Windows writes
and unsaved editor overlays are outside this scope. Starter maintenance and
the mutable documentation preview remain separate. See the [handoff](docs/handoff.md)
for the next decision. No 1.0 candidate has been accepted or published.

### Proposed agent turns

Keep turn IDs fixed when priorities or order change. For a repeatable turn,
cite the ID with the specific tool, platform or workload profile. Each row is
one turn unless it specifies a repeat. Start with the cited requirements, the
relevant fixture or prior evidence, and the named artifact when applicable.
Close with the diff or evidence, the checks run and their result, and any open
dependency in the existing handoff or evidence record. Keep raw host transcripts
with their evidence and carry the result and source link into the next turn.

#### Approve the contract

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-01` | Resolve the schema and rename preview decision | **Complete.** The maintainer approved both choices on December 15, 2026. The PRD and contract record the decisions. | V1, V2, [decision record](docs/requirements/1.0/maintainer-review.md#decisions-for-formal-review) |
| `1.0-02` | Resolve the write authority and legacy receipt decision | **Complete.** The maintainer approved tool binding and verified 0.2.4 receipt lookup on December 16, 2026. | V6, V7, [decision record](docs/requirements/1.0/maintainer-review.md#decisions-for-formal-review) |
| `1.0-03` | Confirm qualification boundaries and thresholds | **Complete.** The maintainer approved the qualification boundaries and thresholds on December 16, 2026. Pin exact profiles before qualification. | V3–V6, V8, [decision record](docs/requirements/1.0/maintainer-review.md#decisions-for-formal-review) |

[Formal approval](docs/requirements/1.0/maintainer-review.md#formal-approval) authorizes planning. Review the implementation plan before execution.

#### Stabilize the installed interface

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-04` | Align advertised mutation request shapes | Catalog schemas describe the accepted preview and apply branches for both tools. Valid and invalid branch fixtures match the published interface rules. | V1 |
| `1.0-05` | Deliver the approved rename preview version contract | A preview represents the approved ty version precondition, and fixtures exercise supplied and absent versions. | V1, V2 |
| `1.0-06` | Verify launch, settings and catalog | The installed CLI accepts the approved settings, advertises exactly nine tools, and passes the schema, defaults and annotation checks. | V1 |
| `1.0-07` | Verify typed failures and receipt responses | A boundary fixture covers each emitted domain code. Response checks distinguish empty success from failure, exercise retryability and redaction, and verify receipt outcomes. | V1, AC-24–AC-29 |

#### Compare installed MCP with direct ty

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-08` | Verify the comparison method | A known-good pair passes. The comparator rejects the five deliberate mismatches and preserves meaningful ranges, duplicates and result distinctions. | V2, AC-11–AC-13 |
| `1.0-09` | Compare definition and references | One tool per turn. Match direct ty and independent expectations for targets and ranges. Include declaration source and decoys for definition, and both declaration flags and multiplicity for references. | V2, AC-02–AC-03 |
| `1.0-10` | Compare diagnostics | Check full and unchanged reports, related diagnostics, and repair or dependency changes against direct ty and independent expectations. | V2, AC-04 |
| `1.0-11` | Compare hover and implementations | One tool per turn. Check real hover content and ranges, or exact implementation locations and the distinction between empty results and unavailable capability. | V2, AC-05, AC-08 |
| `1.0-12` | Compare document and workspace symbols | One tool per turn. Verify hierarchy and ranges for document symbols, or ambiguity, duplicates and resolution for workspace symbols. | V2, AC-06–AC-07 |
| `1.0-13` | Compare rename preview | After the preview contract is settled, match targets, ranges, replacement text, version preconditions and annotations without changing source files. | V2, AC-09, AC-11–AC-13 |

#### Qualify freshness, concurrency and limits

Run each row on one applicable platform profile per turn. Use a separate turn
for each operating profile when collecting measurements.

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-14` | Verify saved edits in open and unopened files | Changes to the queried file and its unopened dependencies both produce current semantic results. | V5, F-01–F-02 |
| `1.0-15` | Verify file and configuration changes | Created, deleted and renamed files have the expected identities and results. A tracked configuration change produces an observable semantic difference. | V5, F-03–F-06 |
| `1.0-16` | Verify stale reads and concurrent invalidation | Controlled races and the approved repetitions produce typed stale failures, zero stale successes, no waiter leaks, and no overlapping ty children. Include diagnostic generation checks. | V5, F-07, F-08, F-11, AC-22–AC-23 |
| `1.0-17` | Verify reads after a write and out-of-scope handling | The first admitted read reflects committed bytes on write platforms. Windows shows saved-edit refresh and zero-write denial. Unreconciled scopes fail with the documented type. | V5, F-09–F-10 |
| `1.0-18` | Verify resource ceilings | Complete boundary and over-limit fixtures for one family per turn. Cover files and scans, LSP framing, result size and waiter admission, timing and preview capacity, and mutation and recovery quotas. | V5, AC-34 |
| `1.0-19` | Verify process lifecycle | Record bounded wait and cleanup outcomes for cancellation, late replies, EOF, ty exit and startup failure. Verify read admission while apply owns the workspace. | V5, AC-35–AC-38 |
| `1.0-20` | Verify offline operation | The preprovisioned adapter starts and serves the saved-workspace fixture offline without opening a listener or fetching dependencies. | V5, AC-39 |
| `1.0-21` | Measure an operating profile | Record the approved cold, warm, changed-workspace, concurrent and teardown measurements for one workload size on one platform. Include samples, tail latency, memory, timeouts and process count. | V5, [operating profiles](docs/requirements/1.0/prd.md#compatibility-and-operating-profile) |

#### Prove guarded writes, recovery and compatibility

Run mutation fixtures on one qualified write filesystem per turn. Native host
approval and denial have their own turns below.

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-22` | Bind a live preview to its originating tool | Apply accepts a live preview only through its originating tool. Missing, expired and foreign previews produce typed failures and zero writes. | V6, M-04 |
| `1.0-23` | Verify write admission and preflight | Disabled and preview calls preserve source. Changed generations, unauthorized targets, invalid edits, unsafe paths and exhausted quota leave the full source tree unchanged. | V6, M-01–M-02, M-05–M-08, M-17 |
| `1.0-24` | Verify exact writes and no-ops | For one write tool per turn, compare expected bytes, file modes and receipts for a successful apply and an explicit no-op. | V6, M-09, M-16 |
| `1.0-25` | Verify failure before and after replacement | Faults before replacement leave the tree unchanged. Recoverable faults after replacement restore verified before-images. Conflicts produce recovery-required lockout. | V6, M-10–M-12 |
| `1.0-26` | Verify crash and restart recovery | Each injected transaction transition yields the correct durable outcome on restart. Disabled startup preserves source with recovery state present. | V6, M-13, AC-33 |
| `1.0-27` | Verify retries and failures after commit | A retry after a lost response returns the retained outcome without a second write. Semantic sync failure after commit preserves a truthful receipt. | V6, M-14–M-15 |
| `1.0-28` | Verify recovery from 0.2.4 state | Replay a preserved 0.2.4 fixture family per turn. Cover interrupted and committed records, then corrupt or conflicting state, disabled startup, and expired previews. | V6, V7 |
| `1.0-29` | Compare documented read workflows across versions | Compare the published wheel with the candidate. Check launch and settings in one turn, then the wire contract and documented results of one read tool per turn. | V7, AC-01 |
| `1.0-30` | Compare documented mutation workflows across versions | Compare same-tool preview and apply behavior, approval annotations, result fields and recovery expectations for one write tool per turn. | V7, AC-01 |

#### Qualify native Codex

The native turns share a public fixture and one approved host profile at a time.
Use the exact candidate wheel for acceptance evidence. Run the read, lifecycle and
controlled-task turns on Linux, macOS and Windows.

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-31` | Verify native discovery and reads | A fresh native session discovers the exact installed adapter and matches independent expected results for all seven read tools. Record disabled-write responses on that host. | V4, AC-14–AC-15 |
| `1.0-32` | Score a controlled task | Run three fresh sessions for one approved task on one platform. Preserve the prompt, chosen identifier and checked answer. Repeat for each of the four tasks and each of the three platforms. | V3, AC-16–AC-17 |
| `1.0-33` | Verify native write approval and denial | On one qualified Linux or macOS profile, exercise one write tool through both denial and approval. The complete source hashes, modes and transformation match expectations. | V4, AC-18–AC-19, M-03 |
| `1.0-34` | Verify Windows write rejection | Confirm disabled and unsupported outcomes, including rejection before source restoration when writes are enabled at startup. | V4, AC-14, AC-33 |
| `1.0-35` | Verify native process cleanup | In one platform profile, record process exits and source hashes across host timeout, ty exit, adapter exit and host EOF. Reference the durable outcome evidence for an admitted interrupted write. | V4, AC-20 |

#### Qualify, accept and publish the candidate

| ID | Turn | Completion check | Reference |
| --- | --- | --- | --- |
| `1.0-36` | Identify the release candidate | Record the immutable commit, wheel and sdist digests, dependency and host pins, fixture versions and applicable gate matrix. Use this identity for the acceptance runs above. If inputs change, repeat the affected checks. | V8 |
| `1.0-37` | Run candidate engineering checks | The existing local engineering gates and three-platform CI pass for the candidate. Dependency and license verification is recorded against the same inputs. | V8, PRD-G09 |
| `1.0-38` | Rehearse candidate delivery | Verify a clean install, strict docs builds and provenance for the exact artifact set. Record the rehearsal result and digests. | V8, PRD-G09 |
| `1.0-39` | Reconcile candidate evidence and record acceptance | Every applicable product gate has an evidence disposition bound to the candidate. Record the maintainer's explicit acceptance after required checks pass. | V8, PRD-G01–PRD-G10 |
| `1.0-40` | Promote and verify the accepted artifacts | After explicit publication authorization, promote the same artifact set and verify registry bytes, a clean registry install, and published documentation. | V8, [artifact provenance](docs/decisions/ADR-0001-001-release-artifact-provenance.md) |

## Separate maintenance

Revisit optional GZ Lite verifier adoption when it can validate the project's
direct unittest hook. Reassess Backplane when project-scoped readiness evidence
and an explicit adoption decision are available.
[Verifier context](docs/handoff.md#toolchain-on-main)
