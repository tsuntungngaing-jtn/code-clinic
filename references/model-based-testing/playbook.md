# MBT — model-based acceptance-driven development

## MB01–MB08 (mapped to existing AUD; no new production approvals)

| Method | Existing phase | Required artifact |
|---|---|---|
| MB01 Freeze | AUD01/L01 | User-approved scope, exact ref, externally observable goal, finite acceptance list, immutable constraints and environment assumptions |
| MB02 Reference model | AUD02/06, L06/08 | Requirement-derived states, events, guards, observable postconditions, explicit failure and recovery paths; independently written oracle |
| MB03 Implementation mapping | AUD03/L04/07 | Each mandatory transition mapped to real entry, producer, artifact, consumer, effect, source ref and test; identify absent/unreachable/incompatible/unknown |
| MB04 Generate/select | AUD04–05 | State/edge/adjacent-edge-pair candidates, named whole-task journeys, invalid-event self loops and boundary/risk sequences |
| MB05 Conformance | AUD04–06 | Execute through actual entry in an isolated system, compare observed state and persistent/external effects against model after each step |
| MB06 Stateful/fault | AUD05–07 | Generated sequences, deterministic crash windows, restart/replay, competing operations, budgets, negative and independent-positive witnesses |
| MB07 Coverage and mutation | AUD07 | Separate planned, attempted, observed, assertion-passed transitions and complete scenarios; retain failures, minimized trace, mutation results and omissions |
| MB08 Acceptance | AUD08 | Exact-head full regression, applicable model checking, CI, mandatory whole-task witnesses and unresolved classifications; no freeze on incomplete software |

## Fixed acceptance before implementation

- For a first field release freeze a finite requirement-derived mandatory scenario set before repair, distinguishing PRE_FIELD_DEV / FIELD_VERIFY / POST_FIELD_REPAIR / FUTURE_EXTENSION if the target uses those categories. New findings are attached to existing requirement/scenario unless genuinely new scope is approved. Classify all currently discoverable missing producers and interfaces in one sweep; do not report each minor patch as final delivery.
- Model the desired system independently of the actual implementation. Do not treat implementation-specific return labels as an oracle. Include both lawful progress and lawful refusal, explicit UNKNOWN, resource/identity/budget invariants, and failure recovery. Do not assume environment eventually succeeds without stating fairness/availability assumptions.
- Prefer shared requirement IDs with Trellis and AR01–12; do not create a parallel registry or a second runtime state machine. Partition complex models into submodels with documented handoff and one required continuous entry-to-effect journey.

## Coverage and mapping

Use clinic_model.py for abstract reachability and counterexamples. Use clinic_mbt.py to enumerate shortest-prefix candidates for reachable edges, adjacent edge pairs and named required journeys; inspect unreachable and missing mappings. The planner does not interpret guards, execute commands, simulate concurrency or verify source refs. Expand guarded states explicitly or use a richer model framework. Generated coverage is only planned coverage, not implementation coverage.

For each edge identify requirement, source state, event, target state, entry, producer, artifact, consumer, postcondition, real effect observer and executable test reference. An absent mapping is an audit finding, not proof that implementation is missing; inspect actual source and mark MISSING_IMPLEMENTATION / UNREACHABLE / INCOMPATIBLE / EVIDENCE_MISSING as appropriate. Record exact version and evidence, not a guessed status. Include explicit negative edges for invalid events and denied operations. If abstract graph cannot express data conditions, use decision tables, boundary values and an independent state/data oracle. Adjacent edge pairs are not all paths or all concurrency schedules.

For actual execution, use existing pytest/unittest integration adapters. Hypothesis: independently maintain a small reference state; rules invoke actual operations; preconditions select legal actions; separate rules for invalid/rejected actions; invariants compare original durable state and actual side effects. Persist reproduction sequences and seeds when supported; minimized failures aid debugging but do not replace deterministic mandatory scenarios. Use isolated test-owned resources, never reset a real ledger. Concurrent tests require explicit barriers/interleavings or a verified scheduler and real shared-state checks, not sequential graph walks.

## Required scenario families (select applicable, justify exclusions)

- Original legal input through real entry to business result; no seeded downstream approval or final state.
- Independent ALLOW, DENY, HOLD, unknown or altered evidence; verify lawful continuation as well as zero forbidden effects.
- Duplicate request, same ID with changed input, lost response before/after effect, durable reconciliation without double invocation.
- Crash before/after commit and before release; restart with new process identity; retain original grant, state, history, operation ID and cumulative budget.
- Competing same resource, independent resource progress, mixed-project faults; check mutual exclusion and actual isolation.
- Version/schema compatibility, expired authority and budget boundary; verify no silent migration/reset.
- Domain-specific acceptance and handoff; evidence is independently observable. A simulated vendor or AI outcome is CONTROLLED_PASS at most, never FIELD_PASS.

## Evidence and stop

Mandatory whole-task journeys must use a single evolving system instance and actual production entry; only necessary external boundaries may be controlled and recorded. Do not concatenate unrelated tests or mock the coordinator. Observe actual effects, e.g. call count, original persisted IDs, ledger snapshot, independent receipt, budget delta, artifact hash. Track exact model digest and implementation SHA, command, exit code, adapters, faults, per-step expected/observed data, full raw evidence, and model limitations. Coverage numerator counts only transitions with observed effect and successful oracle; denominator is frozen applicable set, unreachable/waived listed separately. Report model-derived candidates separately from actual tested cases. A blocked/untested critical edge prevents candidate freeze. New issues outside approved first-field scope do not endlessly extend it; remaining field observations are not software implementation gaps. No background-work claim or fabricated success.

TLA+/TLC checks properties of an abstraction under declared assumptions; MBT checks implementation conformance to selected behaviors; mutation testing checks oracle sensitivity. None alone proves all behavior. No tool, reference source, or skill self-test certifies a target system.
