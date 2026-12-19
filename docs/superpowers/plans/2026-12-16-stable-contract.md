# Stable nine-tool contract implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Stabilize the documented 0.2.4 workflows in 1.0.0 and demonstrate the approved guarantees with one identified candidate.

**Architecture:** Retain the official SDK boundary, saved-workspace coordinator and recoverable POSIX transactions. Keep operation identity in the reviewed plan and validate durable outcomes against its journal. Run direct ty, installed MCP and native Codex as distinct evidence sources.

**Tech Stack:** Managed CPython 3.14.11, uv >=0.13.6 (CI 0.13.15), MCP 2.3.0, ty 1.4.0, unittest. Codex CLI 0.177.4 is the reference host.

**Spec:** [Approved PRD](../../requirements/1.0/prd.md) · [Public contract](../../requirements/1.0/public-contract.md) · [Matrix](../../requirements/1.0/traceability.md) · [Evidence gaps](../../requirements/1.0/evidence-gaps.md)

## Global Constraints

- [Roadmap](../../../ROADMAP.md#proposed-agent-turns) turns 1.0-01 through 1.0-03 are approved. Execute one remaining ID and one named tool, platform or workload per repeat. The maintainer selected subagent-driven execution in a separate worktree on December 16, 2026.
- One workspace, one ty child per adapter, stdio only, operator JSON, no environment overrides, no installation during requests. Preserve paths with spaces and exact URI/zero-based UTF-16 positions.
- Mutations default off. Require independent operator authority, host approval and qualified local storage. Preserve explicit recovery and Windows denial. No new tools, transports or servers.
- Use the matrix rows as the fixture inventory. For each coding turn add the named unittest, run the indicated command before and after the change, then review the diff and commit the tested unit with hooks enabled. Require a specific failing assertion for a behavior change. For existing behavior retain passing evidence and prove the test detects a deliberately wrong expected value.
- Develop against disposable installs. Identify the candidate under 1.0-36 **before** collecting acceptance results. Repeat every applicable check on that exact build. Never count a rebuild, skipped requirement or earlier release as a pass.

## Review Focus

1. A real client derives a mixed preview/apply request from discovery. Both catalog and handler must reject it.
2. A versioned rename requests version zero. Preserve zero independently of snapshot provenance.
3. Two references share a spelling and one appears twice. Preserve multiplicity and target identity.
4. A saved dependency changes while a request waits. Discard invalidated answers and release every waiter.
5. A new receipt loses metadata. Reject unverifiable origin even if the same plan ID still appears on disk.

---

## File map and execution order

Production paths below are relative to `src/gz_mcp_lsp/`. Keep schema presentation in `mcp_api.py`, plan identity in `edit_plan.py`, admission in `mutations.py` and journal validation in `filesystem.py`. Extend the existing tests below. Place new paired comparisons and candidate replay in `tests/integration/`. Keep machine-specific qualification outside routine discovery and record sanitized results in the existing [release evidence](../../evidence/2026-12-13-release-qualification.md). Preserve private raw artifacts outside Git.

### Task 1 — Installed contract (1.0-04 through 1.0-07, V1/V2)

- [x] **1.0-04** Add `test_mutation_catalog_branches` to `tests/test_mcp_api.py`. Inspect SDK tools/list for both tools. For each branch assert the following against its advertised object schema.

```python
self.assertEqual(branch["properties"]["action"]["const"], action)
self.assertEqual(set(branch["required"]), set(valid_arguments))
self.assertIs(branch["additionalProperties"], False)
```

- [x] Run `uv run --locked python -m unittest tests.test_mcp_api tests.test_sdk_contract -v`. Expect the 0.2.4 optional-field catalog to lack disjoint branches. In `mcp_api.py` expose `_mutation_schema(name: str) -> dict[str, Json]` via the SDK catalog response. Keep top-level object type, flat requests and disjoint oneOf branches. Apply requires exactly action and plan_id. Preview requires action and uri plus position/new_name or expected_hash/edits. Close nested objects, constrain hashes and IDs to 64 lowercase hex characters and offsets to nonnegative integers. Keep raw guards for boolean/float forms, keyword checks and dynamic limits. Test mixed keys, explicit nulls, extra nested keys and both valid branches through SDK calls. Re-run to green.
- [x] **1.0-05** In `tests/test_edit_plan.py` and `tests/test_mutations.py` add `test_requested_document_version`. For matching versions 0 and 7, null and unversioned changes, assert `self.assertEqual(file["document_version"], requested)`. Assert a mismatch raises CONFLICT and direct edits omit the field. Run `uv run --locked python -m unittest tests.test_edit_plan tests.test_mutations -v`. After observing the missing projection, carry `PlannedFile.document_version: int | None` from the validated edit through `Mutations._retain` only for rename. Preserve snapshot version and charge result bytes. Repeat the suite.
- [x] **1.0-06** Extend `tests/integration/test_installed_server.py` and `tests/test_config.py` for the exact nine names, annotations, settings defaults, invalid keys/types, nonexistent executable, canonical paths with spaces, disabled mutations and text/structured equality. Run `uv run --locked python -m unittest tests.test_config tests.integration.test_installed_server -v`. Require installed origins outside the checkout. [Development evidence](../../handoff.md#implementation-evidence)
- [x] **1.0-07** Verify all 15 domain codes at the SDK tool boundary. Assert code, redaction and retryability including both `TIMEOUT` and `WORKSPACE_BUSY` variants. Check empty success, cancellation outside the envelope, rollback and postcommit refresh failure separately. Document the distinctions in the tool and recovery references. [Development evidence](../../evidence/2026-12-13-release-qualification.md#050-typed-outcome-development-verification)

### Task 2 — Paired semantic comparisons (1.0-08 through 1.0-13, V2)

- [ ] **1.0-08** Create `tests/integration/test_semantic_pairs.py` with `test_comparator_controls`. In new `tests/integration/semantic_pairs.py` implement `assert_pair(operation: str, direct: object, installed: object, expected: object) -> None`. Require equality of both normalized projections with independent fixture expectations. Use sorted lists only for unordered collections. Preserve all duplicate entries, nullable selections, source provenance and hierarchy.
- [ ] Run `uv run --locked python -m unittest tests.integration.test_semantic_pairs -v`. First observe the missing comparator. Then require the known-good pair to pass and `with self.assertRaises(AssertionError): assert_pair(operation, direct, altered, expected)` for each wrong identifier position, changed span, removed reference, added duplicate and substituted result.
- [ ] Reuse `tests/integration/support.py` and `mutation_support.py` for installed sessions. Capture direct LSP in a separate ty process with matched initialize capabilities, encoding, saved bytes, dependencies and document versions. Compare request coordinates before response projection. Keep raw pairs and independent expected values for every case. Re-run the same suite after each row below and require 100% agreement.

| Turn | Independently checked result |
| --- | --- |
| 1.0-09 | Definition with decorators, selection vs full source, external target and decoy. References with both declaration flags and non-BMP prefixes. |
| 1.0-10 | Full and unchanged pull diagnostics keyed by prior result, related reports, repair and changed dependency. |
| 1.0-11 | Real hover variants and ranges. Implementations with matches, empty success and unsupported capability. |
| 1.0-12 | Document hierarchy vs flat symbols. Workspace ambiguity, URI-only entries and capability-gated resolution. |
| 1.0-13 | Rename WorkspaceEdit target set, ranges, text, versions and annotations. Compare dry-run after-images independently and confirm unchanged source. |

### Task 3 — Freshness, ceilings and lifecycle (1.0-14 through 1.0-21, V5)

- [ ] **1.0-14 and 1.0-15** Extend `tests/test_workspace.py`, `tests/test_documents.py` and `tests/integration/test_session.py` for queried and unopened file changes, create/delete/rename, config and dependency changes. Assert exact new semantic answers and changed generation, preserving stable identities for unchanged inputs. Run `uv run --locked python -m unittest tests.test_workspace tests.test_documents tests.integration.test_session -v`.
- [ ] **1.0-16 and 1.0-17** Add `test_change_during_pending_read` with deterministic barriers around dispatch and reconciliation. Change an unopened dependency, release the reply and assert `self.assertEqual(error.code, "STALE_DOCUMENT")`. Reuse the preceding suite for F-01–F-11. Record 20 race-suite repetitions per platform with zero invalidated successes, leaked waiters or overlapping children. Check the first admitted read after commit on Linux/macOS. On Windows record external saved refresh and denied write separately. Reject unreconcilable scope.
- [ ] **1.0-18** Cross each [contract limit](../../requirements/1.0/public-contract.md#limits-and-lifecycle) at the bound and one unit above. Extend `tests/test_results.py`, `tests/test_workspace.py`, `tests/test_lsp_transport.py` and `tests/test_filesystem.py`. Assert complete cardinality at the bound, actual contextual error beyond it, unchanged bytes and bounded recovery. Run `uv run --locked python -m unittest tests.test_results tests.test_workspace tests.test_lsp_transport tests.test_filesystem -v`.
- [ ] **1.0-19 and 1.0-20** In `tests/integration/test_interoperability.py` and `tests/test_lsp_transport.py` force timeout, cancellation, late reply, EOF and child death. Run `uv run --locked python -m unittest tests.integration.test_interoperability tests.test_lsp_transport -v`. Record elapsed shutdown, child identities and waiter cleanup. Separately observe preinstalled CLI startup and calls offline with process/network tracing on each OS. Require no listener, installation or fetch.
- [ ] **1.0-21** Create an opt-in `tools/measure_operations.py` with `main() -> int`. Run `uv run --locked python tools/measure_operations.py --profile 100 --manifest /absolute/path/to/candidate.json` for each profile (100, 1000, 5000, 10000). Read the manifest defined in Task 6. Generate approximately 1, 8, 32 and just under 64 MiB respectively within the tracked-file bounds. Record cold, first, changed, concurrent and teardown calls and 30 warm samples per representative operation/profile. Include all reads and applicable previews, disposable commit/recovery runs, raw timings, median, p95, max, memory, timeouts, workload and process counts. Flag missing observations. Apply no universal latency threshold.

### Task 4 — Authority, recovery and upgrade (1.0-22 through 1.0-30, V6/V7)

- [ ] **1.0-22** Add `test_wrong_tool_apply` in `tests/integration/test_mutations.py` for both directions. Attempt the wrong operation before the correct one. Include missing, expired and foreign plans. Expect the shared dispatcher to fail the negative control. Run `uv run --locked python -m unittest tests.test_mutations tests.integration.test_mutations -v`.

```python
denied = await client.call_tool(other_tool, {"action": "apply", "plan_id": plan_id})
self.assertTrue(denied.is_error)
self.assertEqual(self.images(), before)
correct = await self.apply(client, plan_id, original_tool)
self.assertEqual(correct["result"]["plan_id"], plan_id)
```

- [ ] Pass the handler name from `mcp_api.py` to `Mutations.apply(self, operation: str, plan_id: str) -> Result` and through both checks in `_apply`. Set `EditPlan.operation` at construction in `edit_plan.py` before calculating the digest. Bind it in a new private plan payload version. Keep public schema version 1. Reject foreign live plans as unavailable (PLAN_EXPIRED) without consuming the original. Update internal callers. Implement the durable check in 1.0-27 in the same change before enabling the new write path. Re-run both suites.
- [ ] **1.0-27** Extend `tests/test_filesystem.py` and `tests/integration/test_startup_recovery.py` with `test_receipt_tool_after_restart`. Deny wrong-tool lookup, then get the original result with unchanged source, even after another edit. In `filesystem.py` add `Transactions.lookup(self, operation: str, plan_id: str) -> TransactionReceipt | None`. Use the same transaction descriptor to validate journal digest, workspace identity, operation, terminal decision and receipt binding. Use this lookup before and after exclusive admission. Reject unverifiable records, preserve lockout and never reapply on lookup failure. Test lost reply and failed semantic refresh after commit.
- [ ] **1.0-28** Before accepting that change, generate 0.2.4 records from the verified published wheel on each write profile. Require positive legacy evidence from the validated original plan structure, digest and matching journal/receipt in the same workspace and private state. Never infer legacy from missing operation alone. Test stripping the field, corrupt and conflicting records, wrong workspace, disabled startup, interrupted recovery, expiry and lookup through either authorized tool. If older formats cannot be distinguished safely, retain denial and report the compatibility gap. Do not claim V7.
- [ ] **1.0-23, 1.0-24, 1.0-25 and 1.0-26** Extend `tests/test_filesystem.py`, `tests/integration/test_mutations.py` and `tests/integration/test_recovery.py` using M-01–M-17. Compare complete file sets, identity, bytes and mode for rejected preflight, exact replacement, no-op, rollback, external conflict and every crash transition. Preserve later edits and require lockout for unresolved recovery. Run `uv run --locked python -m unittest tests.test_filesystem tests.integration.test_mutations tests.integration.test_recovery tests.integration.test_startup_recovery -v` after each recovery change. Require all applicable cases on both write profiles.
- [ ] **1.0-29 and 1.0-30** Create `tests/integration/test_consumer_replay.py` for documented requests and expected semantic responses. In `tests/integration/support.py` add `install_wheel(wheel: Path, outside: Path, lock: Path) -> Path` for supplied, hash-verified artifacts. Keep ordinary discovery offline with the local wheel. Run `uv run --locked python -m unittest tests.integration.test_consumer_replay -v` and repeat the corpus against separately installed 0.2.4 and candidate wheels. Compare settings, launch, seven reads, same-tool previews/applies, approvals and recovery. Allow only documented compatible differences. Record exact before/after maps and rejected inputs.

### Task 5 — Native host qualification (1.0-31 through 1.0-35, V3/V4)

- [ ] Use the [native procedure](../../evidence/2026-12-13-release-qualification.md#native-host-acceptance) with the Task 6 pins and public fixture. **1.0-31** Record fresh discovery, seven actual reads and independent answers on Linux x86_64, macOS arm64 and Windows x86_64.
- [ ] **1.0-32** Run definition, references, ambiguous discovery and type/diagnostic inspection three times each per platform in fresh sessions. Give intent and a decoy without coordinates. Retain all prompts, arguments, actual results, answers, model, settings and reviewer mode. Score exact targeting and evidence use independently. Require 12/12 per platform, 36/36 total.
- [ ] **1.0-33 and 1.0-34** Exercise both tools under native human or programmatic approval and denial on each write profile. Record the actual reviewer, unchanged preview/denial maps and exact authorized outcomes. Confirm Windows disabled calls and enabled startup denial before restoration.
- [ ] **1.0-35** Force host timeout, ty exit, adapter exit and EOF. Record bounded cleanup and zero orphan processes. Reconcile admitted commits against M-13–M-15.

### Task 6 — Candidate controls (1.0-36 through 1.0-40, V8)

- [ ] **1.0-36** Before acceptance runs, freeze a clean commit and artifact set under [ADR-0001](../../decisions/ADR-0001-001-release-artifact-provenance.md). Keep a private `candidate.json` per profile with commit, wheel, sdist, lock and fixture paths and SHA-256 digests for files, installed CLI and ty paths, OS/architecture, mount/filesystem, Python, SDK, ty, Codex CLI, model and reviewer method. Verify hashes and installed origins before use. Requalify affected evidence after any input change.
- [ ] **1.0-37** Run the [project gate](../../../AGENTS.md#gate), separate hygiene tests, C901 ≤20, qualified gz-mindload ≤15 and Lizard ≤20 at function/module/overall levels. Check exact-commit three-platform CI, provenance, freshness, licenses, advisories and every skip. Keep native and SDK evidence separate.
- [ ] **1.0-38** Rehearse a clean install outside the checkout and strict manual and Pages builds using `.github/workflows/docs.yml`. Verify links, artifact identity and promotion provenance. No publication.
- [ ] **1.0-39** Record the candidate and AC-01–AC-39, F-01–F-11, M-01–M-17, V1–V8 and PRD-G01–G09 results in release evidence. Missing, failed or stale required evidence blocks acceptance. Obtain explicit maintainer acceptance of this candidate for G10.
- [ ] **1.0-40** Stop until separately authorized to publish. Only then promote the same reviewed bytes, verify GitHub and PyPI digests, clean installed smoke, tagged and stable manuals and Pages. Reconcile release evidence, roadmap and changelog after verified shipment.
