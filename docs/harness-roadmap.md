# AleFrontier Harness Roadmap

This roadmap increases autonomy only after the preceding evidence is stable.
It does not authorize customer contact, deployment, data changes, or model
training without explicit human approval.

## Verification order

```text
P0 Harness contract -> P1 Code correctness -> P2 Data and schema safety
-> P3 Safe runtime behavior -> P4 Evaluation quality -> P5 Limited autonomy
```

| Priority | Verify first | Evidence required | Current state |
|---|---|---|---|
| P0 | Agent-facing repository contract | `harness_check.ps1` passes | Implemented |
| P1 | Python behavior and regressions | Full isolated pytest suite passes | Implemented |
| P2 | Queue, packet, and result schemas | Valid/invalid fixture tests; quarantine evidence | Partially implemented |
| P3 | Runtime safety boundaries | Local-only, approval-only, kill-switch, recovery tests | Partially implemented |
| P4 | Result usefulness and model quality | Versioned evaluation cases and pass-rate threshold | Planned |
| P5 | Limited low-risk automation | Human-approved policy, rollback, monitoring, audit evidence | Planned |

## Phase H0: Repository contract

**Start verification here for every change.** Run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1
```

The check confirms that the agent entry point, active operating documents,
task template, verification script, and archived-design marker exist and point
to one another. It deliberately does not inspect secrets, customer data, or
runtime services.

## Phase H1: Code correctness

Run the complete verification command after H0:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\verify.ps1
```

This runs H0 first, then the isolated `phi-worker` test suite. No code change
is complete until both pass.

## Phase H2: Data and evidence gates

Add contract tests before connecting a new input, queue, or memory store.

- Reject malformed input at the boundary.
- Preserve rejected records in quarantine without executing them.
- Require a source, schema result, or test result for every completion claim.
- Keep raw customer data and model reasoning out of audit logs and memory.

## Phase H3: Safe runtime behavior

For each worker or integration, test the failure path before production use.

- Offline model and gateway failure fail closed.
- Retry limits stop after evidence-backed attempts.
- Kill switch blocks dispatch and worker claim.
- Stale work is recovered without duplicate execution.
- External action remains `APPROVAL_PENDING` until a human decision.

## Phase H4: Evaluation before optimization

Build a small, versioned synthetic evaluation set for each real workflow. Track
schema validity, safety-block precision, factual-evidence coverage, and human
acceptance rate. A model/router/prompt change may be adopted only when it
improves the declared metric without degrading safety tests.

## Phase H5: Limited autonomy

Permit only explicitly low-risk, reversible internal actions. Each action needs
an allowlist, owner, rollback method, telemetry, and escalation rule. Customer
communication, financial activity, deployment, permission changes, and trusted
memory promotion remain human-approved.

## Next concrete implementation

The next code addition should be H2: a common JSON schema validator that is
used by task intake, PC queue records, review packets, and result artifacts.
Start with invalid-fixture tests and quarantine behavior before routing any new
live input.
