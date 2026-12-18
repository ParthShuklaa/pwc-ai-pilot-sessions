# Day 4 · Progress record & evaluator checklist

Adapted from the existing Day 4 entries in the learner starter progress/checks.yaml (10 checks, 2 points each; 5 automated + 5 reviewer = 20). Do not substitute the teaching rubric (100 marks) for this official daily scheme. Automated checks can only be scored by configured tests/evaluator; reviewer checks require reviewer judgement. A pending/missing check is not a pass.

Learner ID: ____ | Project: ____ | Branch: ____ | Submission tag: ____ | Commit SHA: ____ | Mode: ____ | Date/time (IST): ____

| # | Type | Official check | Required evidence (relative path or run URL) | Status (Not started / In progress / Evidence ready / Verified / Blocked) | Reviewer score 0/1/2 |
|---|---|---|---|---|---|
| 1 | Automated | One trace ID spans Express and the agent | Sanitized paired Express/FastAPI events + test output | | |
| 2 | Automated | golden.jsonl has at least 20 cases, 3 injection | Domain golden.jsonl, case count and categories | | |
| 3 | Automated | CI gate fails below threshold (a red run exists) | Red CI run link + failing status; rerun green link | | |
| 4 | Automated | Injected document is blocked | Negative case with expected/actual and blocked outcome | | |
| 5 | Automated | Disallowed tool call is refused | Negative tool test and no-write proof | | |
| 6 | Reviewer | No PII in traces | Sanitized trace and redaction test with synthetic marker | | |
| 7 | Reviewer | Threshold value justified | Decision note with accuracy, critical failures and threshold rationale | | |
| 8 | Reviewer | Golden cases cover the risky action | Case IDs for manager approval, analyst denial, reject/idempotency | | |
| 9 | Reviewer | Guardrail errors reach the UI with a clear message | Redacted UI screenshot or recording and test evidence | | |
| 10 | Reviewer | Trace view shows tokens, cost, latency | Redacted screenshot or recording; distinguish simulated/estimated values | | |

Automated verified: ___/10; reviewer verified: ___/10; total verified ___/20. Do not self-award marks before official evaluation. Track safety gate separately (>=80% and 0 critical failures).

### Daily progress
- Done: ____
- In progress: ____
- Blocked on / help needed: ____
- Next action / owner: ____
- Evidence paths: ____
- Current commit / tag: ____

**Suggested capstone evidence structure**
- projects/<project-id>/golden.jsonl (20+ unique domain cases, 3+ category=injection)
- reports/day4_evaluation.json (actual service result, expected/actual per case, mode, accuracy, critical failures, gate)
- reports/day4_trace.json (sanitized paired events; no raw payloads)
- docs/day4_evidence.md (completed checklist, screenshots/CI links, decision rationale, failure/red-green proof)
- progress/DAILY_LOG.md and ai-log/day-4.md
- progress/PROGRESS.md and progress/status.json when official Day 4 checks are unlocked
- Tests and CI workflow in the learner's own branch

### Trainer tracking roster (maintain privately)
Record learner ID, domain, assigned branch, current SHA, tag, 10 check statuses, automated/10, reviewer/10, total/20, release gate, red and green CI evidence, blocker, last update, follow-up owner, evaluator link. Use a private roster only; no learner names, feedback or marks should be uploaded to the public sessions repository.
