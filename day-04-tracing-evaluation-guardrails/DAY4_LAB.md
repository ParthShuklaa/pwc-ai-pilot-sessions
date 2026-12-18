# Day 4 — 100-minute implementation lab
Use your assigned learner/l0X branch in the shared learner repository or an approved separate practice branch. Do not create a fork just to satisfy an old tracker. Verify your branch and do not commit .env.

| Time | Implement | Evidence |
|---|---|---|
| 0–25 | Pass a valid W3C traceparent from Express to FastAPI. Associate trace ID with run ID. Collect node names, durations and safe status. Restrict access using existing role checks. | One clean trace and one pause; JSON/screenshot contains no raw question, tool args, credentials. |
| 25–50 | Create at least 20 domain JSONL cases, including at least 3 injection cases. Include normal, edge, failure, risky-action, and adversarial examples. Include expected categorical outcome, evidence IDs if relevant, critical flag. Evaluate actual API responses. | Case IDs, expected/actual, pass rate, critical failures and mode. |
| 50–75 | Detect suspicious input/retrieved content; validate allowed tools and schema; require manager action bound to exact call. Keep Day 3 RBAC/idempotency. | Unknown tool denial, injected note block, analyst denial, manager-approved write exactly once. |
| 75–90 | Write a local gate and GitHub Actions workflow. Gate at >=80% AND zero critical failures. | Red example with exit 1, green with exit 0, safe result. |
| 90–100 | Push reviewed files using SUBMISSION_STEPS.md, fill worksheet, 3-minute viva. | Branch, commit SHA, README paths. |

## Implementation checklist
Follow the official 10-check, /20 tracker in PROGRESS_CHECKLIST.md. The separate 100-mark teaching rubric is not the official daily score.
- [ ] POST /runs returns trace_id; GET /runs/:id/trace authorised and safe.
- [ ] Test invalid trace context and correlated spans; status on error; distinguish human wait.
- [ ] Tool calls known, typed and approved where risky; mixed calls fail safely.
- [ ] Inputs/tool outputs treated as untrusted, no full prompt in trace; no secrets.
- [ ] Evaluate the actual capstone API in mock mode; distinguish the reference training adapter from the service.
- [ ] Submit golden.jsonl with 20+ domain cases, 3+ explicitly labelled injection scenarios, and risky-action coverage.
- [ ] Test unsupported record and controlled failure. Mark safety failures critical.
- [ ] Report mocked latency/cost separately from live usage; don't claim real performance.
- [ ] Commit dataset, evidence (sanitised), workflow, explanation and test output.

## Viva
Show the actual trace for a clean run; explain where a tool error occurs; justify your evaluation labels; demonstrate approval pause; execute negative case; explain residual safety risk. 
