# System Implementation Engineering (SIE) — Code Clinic v0.4.7

Engineering adaptation, REFERENCE_ONLY. Reuse AUD01–08, ARE, BLE, MBT and SRE; no additional production gate or parallel authority system. The purpose is working software, not another audit. Read routing-cards.json; the source archive has 23 concept cards, 8 candidate rules, 0 formulas, partial chapter coverage and missing DDIA ch12. DDIA is the 2017 edition, not the second edition. Upstream verified is not independent verification by Code Clinic.

## Implementation slices

| Slice | Source routing | Concrete work | Observable result |
|---|---|---|---|
| SIE01 service lifecycle | WI1-C01/C03, WI2-C08/C12 | Reuse enrolled service launcher; distinguish request, running process, ready application, stopped, unknown. Coordinate owned instance only. | Real process and application handshake matching original config; repeat and restart tests |
| SIE02 authority and isolation | WI1-C02/C07, WI2-C09/C10, R07 | Distinguish stable authorization from short-lived instances. Verify actual OS identity and allowed/denied behavior with test-owned resources. Independent observer and signer, original trust only. | Authentic observations bound to process instance/configuration; independent reject and publish tests |
| SIE03 durable recovery | DDIA-C03/C04/C05/C07/C08/C09/C11, R03–R05/R08, WI2-C11 | Reconcile original ID and committed effect after timeout; retain state, history, budget; scope concurrency; preserve version compatibility. | Original ledger and operation IDs, actual effect count, conflict rejection and crash/restart tests |
| SIE04 provider lifecycle | WI1-C01, DDIA-C08/C11, existing ARE04/06 | Read installed provider protocol; separate thread/turn IDs from process identity. Resume/read original operation rather than blindly start another. | Actual controlled protocol exchange and original task readback |
| SIE05 system integration | existing BLE/MBT + R04/R05 | Execute one evolving production entry journey from original legal input, not a composition of mock-only tests. | Per-step durable effect, independent oracle, failure and mutation tests, exact-head CI |

## API reference index (checked 2026-12-11)

- MS-01: Microsoft IRegisteredTask::Run — https://learn.microsoft.com/zh-cn/windows/win32/api/taskschd/nf-taskschd-iregisteredtask-run ; parameter substitution into existing actions. Does not prove a task is ready or authorized.
- MS-02: Microsoft Service State Transitions — https://learn.microsoft.com/en-us/windows/win32/services/service-status-transitions ; pending and completed states. Actual application readiness is separate.
- MS-03: Microsoft Job Objects — https://learn.microsoft.com/en-US/windows/win32/procthread/job-objects ; process groups and lifecycle. A job object alone is not a security boundary.
- MS-04: Microsoft Securable Objects — https://learn.microsoft.com/en-us/windows/win32/secauthz/securable-objects ; security descriptors. Verify actual platform permissions and separate identities.
- OA-01: OpenAI Codex platform — https://developers.openai.com/blog/codex-as-a-platform ; documented thread/turn/event lifecycle.
- OA-02: OpenAI Codex app-server — https://developers.openai.com/siwc/token-sharing-open-source/codex-app-server ; restart/resume saved thread in the documented sign-in scenario. Check actual installed provider schema/version; do not generalize to arbitrary exactly-once operations.
- DB-01: SQLite atomic commit — https://www.sqlite.org/atomiccommit.html ; transaction guarantees depend on journal mode, filesystem and durability assumptions. Never claim atomicity for external effects.
- TEST-01: Hypothesis stateful tests — https://hypothesis.readthedocs.io/en/latest/stateful.html ; generated action sequences and invariants, with actual production adapters and independent oracle.

## Reference implementation inventory

Run python examples/system_reference.py -v in an isolated development environment. REF01 portable child/config handshake and REF05 SQLite readback after a lost commit reply have two executable tests. These demonstrate concepts only, not actual Windows account isolation, scheduler registration, independent signing, provider API, or target integration. REF02 Windows lifecycle, REF03 real isolation observation, REF04 independent proof producer, REF06 real provider resume, REF07 full target entry acceptance remain NOT_RUN / target-specific. Do not install extra SDKs or create credentials just to satisfy this list. The reference lab uses fixed child code and a temporary toy DB, never production files.

## Execution discipline

1. Check exact target checkout, write permission, test dependencies and execution environment before committing implementation. Connector-only writes are not local regression evidence; if checkout unavailable use authorized isolated CI or provide a concrete patch and clearly report unrun tests. Never present a skill version or green baseline as proof of target correctness.
2. Freeze finite target and acceptance list. Map missing producer to actual API, consumer, durable effect, ownership and test; identify unavailable external boundary separately from missing software.
3. Reuse original authority, role accounts, operation identifiers, Coordinator and Clock. No new project approval, reset, downgrade, synthetic proof or fake success. Use only explicitly authorized test resources.
4. Implement and test the continuous path. Include lost-response, conflicting ID, stale instance, genuine deny, independent review, and valid progress tests. Test-owned OS/provider/vendor boundaries may be controlled if recorded; do not preseed the artifact being tested.
5. Report exact SHA, commands, exit codes, actual observed state and untested conditions. Stop at the user-defined finite target; do not expand to unrelated features.

Paper2Simu example: F01 = SIE01/04; F02 = SIE02; F03 = SIE03/04; ST003-T01–T08 = SIE05. This is reference routing only and does not change its production requirements.
