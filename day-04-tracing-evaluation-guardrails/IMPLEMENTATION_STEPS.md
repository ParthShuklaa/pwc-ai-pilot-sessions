# Day 4 · Implementation steps, in deck order

**Outcome:** one trace ID spans Express and Python, a domain-labelled 20-case golden set (3+ injection cases) gates releases, and injected documents / disallowed tools are blocked with a clear UI message.

This classroom pack is separate from your actual capstone. Run the demos in mock mode first, then implement and verify the controls against your own MERN / agent service. Do not claim a standalone demo result as a capstone result.

| Section | Notebook | Your repo |
| --- | --- | --- |
| Day 3 smoke test | — | Step 0 |
| Structured tracing / OTel | NB1 | Steps 1–3 |
| Golden data and evaluation | NB2 | Steps 4–5 |
| Guardrails and safe telemetry | NB3 | Steps 6–7 |
| CI gate | NB4 | Step 8 |
| Trace UI and proof | NB1/NB4 | Step 9 |
| Progress and submission | — | Steps 10–11 |

## Step 0 · Safely get Day 4 code

In Nuvepro, stay in your personal assigned branch (example learner/l05), not main. Verify origin, branch, and clean working tree first:

```bash
git remote -v
git branch --show-current
git status --short
git fetch origin
git log -1 --oneline origin/main
```

Only **after the trainer confirms** that Nuvepro main has been updated with Day 4, merge today's boilerplate from your own branch:

```bash
git switch learner/l05  # CHANGE: your assigned ID
git status --short      # stop unless clean; commit/review your own work
git merge origin/main
git check-ignore .env
```

Resolve conflicts carefully; preserve your own project, .env, docs, reports, AI log and daily progress; do not reset or replace your branch. Notify the trainer if a Day 4 starter is not yet available. Until then follow the implementation steps manually in your existing branch; do not pretend that Day 4 tests are unlocked.

Start the three services using Day 3 instructions; confirm read-only request, approval pause, analyst 403, manager resume and audit remain functional.

## Step 1 · Run the notebook and trace demo
Run NB1 or python demos/demo_trace.py from the session pack root. Locate trace ID, run ID, span, duration and error state. Distinguish a human approval wait from processing latency.

## Step 2 · Propagate a common trace
In Express, create or validate a W3C traceparent, forward it to FastAPI, and associate the active trace with the business run. Across resume, preserve the trace association; do not pass JWT or log credentials. Test a valid header and invalid one. Record two sanitized linked events with matching trace IDs.

## Step 3 · Instrument safe traces
Add safe metadata for model/tool/approval/error spans. Keep payloads, PII, credentials, JWT and unredacted customer data out. Restrict access to trace endpoints using existing RBAC. OpenTelemetry export is optional in the classroom unless the trainer has configured a collector.

## Step 4 · Build domain golden cases
Run NB2. Create projects/<your-project-id>/golden.jsonl with 20+ unique cases, 3+ labelled injection cases and expected outcomes. Include normal, edge, failure and risky-action cases; make the expected category explicit before running. Suggested case fields: id, category, question, expected, critical. Treat unsafe writes, data exposure and injection success as critical. Use synthetic data only.

## Step 5 · Evaluate real responses
Call the actual capstone API in mock mode. Store sanitized results with case ID, expected, actual, pass/fail, critical flag, failed case IDs, accuracy and mode in reports/day4_evaluation.json. Gate if accuracy >= 80% AND critical failures = 0. Justify your threshold and demonstrate how one failure was repaired. This is a training threshold, not proof of production readiness.

## Step 6 · Guard against injection
Run NB3 / python demos/demo_guardrails.py. Treat both user and retrieved text as untrusted. Verify an injected document is blocked; add an injection case relevant to your business domain. Explain limitations of keyword matching; do not expose raw content in logs.

## Step 7 · Enforce tool and approval controls
Refuse unknown/disallowed tools before calling; validate arguments, recheck role, bind risky approvals to the precise call and preserve idempotency. Check analyst refusal, approved manager call once, rejected call with no side effects. Test no sensitive trace data.

## Step 8 · Create the CI gate
Run NB4. Build the gate in your own code, based on actual service evidence. Adapt ci/day4-eval.yml (or .github/workflows/day4-eval.yml in the standalone pack); a copied mock adapter passing is not capstone CI. Demonstrate one red run below gate and one green run, with exit status, linked commit/run URL, mode and no secrets. If CI unavailable, keep local proof and label the CI check pending until validated.

## Step 9 · Show evidence in React
Render a sanitized trace view with tokens, latency and cost (label estimates/simulated values). Map guardrail refusals to human-readable messages. Do not show the hidden prompt, untrusted full document or credentials.

## Step 10 · Check progress
Use PROGRESS_CHECKLIST.md (official 10 checks /20). The existing command, once Day 4 tests and configured checks are available, is:
```bash
python tools/check_progress.py --day 4
```
If Day 4 shows locked/pending, record it and do not mark it passed; keep the evidence checklist. The local checker in tools/check_day4_evidence.py checks evidence completeness, not official marks or functional correctness.

## Step 11 · Submit and explain
Use SUBMISSION_STEPS.md, not a guessed branch/tag. Submit your own branch and learner-specific tag, daily log, AI log, links and sanitized proof. Demonstrate one trace, red/green eval, blocked injection and approved risky action during viva.
