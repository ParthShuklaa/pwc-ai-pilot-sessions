# PwC Full-Stack AI Pilot — Day 4 learning pack
**Day 4: tracing, evaluation, guardrails and release evidence.** Start with the four Colab notebooks (upload .ipynb to Colab or open from GitHub). Completely synthetic invoice data; no credentials. The standalone adapter is a behavioural teaching simulation, not the actual MERN/LangGraph service; apply the patterns to your capstone and evaluate it separately.

## Start here

| File | Purpose |
|---|---|
| [IMPLEMENTATION_STEPS.md](IMPLEMENTATION_STEPS.md) | Day 4 capstone instructions in deck order |
| [SUBMISSION_STEPS.md](SUBMISSION_STEPS.md) | Nuvepro learner branch, unique tag, evidence and ZIP fallback |
| [PROGRESS_CHECKLIST.md](PROGRESS_CHECKLIST.md) | Official 10-check, /20 daily evidence tracker |
| [DAY4_LAB.md](DAY4_LAB.md) | 100-minute practical activity |
| [glossary.md](glossary.md) | Key concepts |
| [troubleshooting.md](troubleshooting.md) | Fixes and safe fallback |
| [notebooks/](notebooks/) | Four commented Colab demos |
| [diagrams/](diagrams/) | Three illustrated reference diagrams |

Use at least 20 domain cases including 3+ injection cases in your own capstone. The Day 4 tracker may show locked/pending until the trainer releases fully configured Day 4 tests. Check evidence completeness with the optional preflight, not as official marks:

```bash
python tools/check_day4_evidence.py --repo /path/to/capstone --project your-project-id
```

## Run locally (Python 3.11+)
```sh
python demos/demo_trace.py
python demos/demo_guardrails.py
python demos/eval_runner.py --baseline  # expected exit 1
python demos/eval_runner.py             # expected exit 0
python -m unittest discover -s tests
```

- Colab 01: W3C correlation, safe events, timeout.
- Colab 02: labelled cases, deterministic scoring, extension.
- Colab 03: input and retrieved-content guard, tool allowlist, RBAC, safe export.
- Colab 04: red → green, nonzero CI exit.
- `data/golden_cases.jsonl` 20 independently labelled synthetic cases, including four category=injection cases. Adapt them rather than submitting the reference dataset.
- `DAY4_LAB.md` capstone implementation and submission criteria.
- `SCENARIO_MATRIX.md` domain transfer.
- `QUIZ.md` learner questions.
- `CAPSTONE_WORKSHEET.md` guided design and evidence record.
- `.github/workflows/day4-eval.yml` example workflow at repository root; change paths if nested.

### Important limits
Training threshold 80% AND zero critical failures. These are deterministic adapter tests, not live model quality. The local trace adapter is not an OpenTelemetry collector; real SDK and exporter configuration is optional. Keyword guardrails are bypassable; production needs layered security, validated arguments, exact approval binding, access control, secure persistence/retention and monitored evaluation. Never use real client data. For capstone deployment, test actual endpoints, role boundaries and mock/live separately.
