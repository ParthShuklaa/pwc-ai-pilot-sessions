# Day 4 troubleshooting

| Problem | Next action |
|---|---|
| Day 4 tracker says locked/pending | Trainer must provision Day 4 tests and progress configuration. Keep the evidence checklist; don't edit scores. |
| Shared main not updated | Stay on assigned learner branch; work from manual guide or wait for trainer. Do not merge another learner's branch. |
| Trace ID mismatch | Inspect traceparent validity and propagation, then compare sanitized events. |
| Golden case count too low | Add labelled real-domain examples, 20+ total and 3+ injection; do not duplicate IDs. |
| Baseline gate exit 1 | Intentional in teaching demo. For capstone, inspect case outcomes and fix actual code; report rerun. |
| CI unavailable | Save local gate exit code and sanitized evidence; label official CI pending until a real run exists. |
| Guardrail logs contain raw PII | Stop and remove/redact at source; review access and evidence before publishing. |
| Wrong role reaches risky tool | Recheck server side role, explicit approval binding, schema and allowlist; demonstrate no side effects. |
| Push blocked | Follow SUBMISSION_STEPS.md ZIP fallback. Never push to shared main. |
