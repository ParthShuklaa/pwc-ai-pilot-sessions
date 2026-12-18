# Day 4 · Submission steps (Nuvepro lab)

**Submission deadline:** follow the trainer's announced cutoff; the Day 3 convention was 5:00 pm IST. The official daily score is /20 (10 checks), not the 100-mark teaching rubric.

## 1. Verify your repo and branch
Your designated lab repository, as documented in the Day 3 starter:
https://github.com/nuveprogithub1796465779388_Nuvepro/pwc-capstone-lab

```bash
git remote -v
git branch --show-current
git status
```

Work only on your own assigned learner/l0X branch. Example: L05 → learner/l05. Do not push to main, another learner's branch, or the trainer's personal learning-materials repo. If branch or remote is wrong, stop and ask the trainer.

## 2. Complete and verify the evidence
- 20+ labelled domain golden cases including at least 3 injection cases, risky-action tests, and explicit expected results.
- Actual service evaluation results in mock/live mode (label which); red gate (below threshold or critical failure) and green gate; never use the standalone simulation as your capstone proof.
- Trace across Express and FastAPI, tool refusal/injected document proof, sanitized UI with cost/tokens/latency, safe audit records.
- Complete PROGRESS_CHECKLIST.md as docs/day4_evidence.md, progress/DAILY_LOG.md (Day 4), ai-log/day-4.md; links to CI/evidence and decision note.
- Run your relevant backend/frontend regression tests. Once the trainer has provisioned Day 4 tests and the evaluator config, run:
```bash
python tools/check_progress.py --day 4
```
Inspect progress/PROGRESS.md and React Progress page. If Day 4 is locked or checks are pending, disclose it; use the checklist until the trainer unlocks the evaluator.

## 3. Review staged files and commit
Do not commit .env, .env.* secrets, JWT, unredacted PII or agent-service/.data/; exclude checkpoint DBs and generated private logs. Before committing inspect changed files and staged diff; select only intended source, tests and sanitized evidence.

```bash
git status --short
git check-ignore .env
git add <reviewed-paths>   # replace with the files you reviewed; never paste literally
git diff --cached --stat
git diff --cached
git commit -m "Day 4: tracing, evaluation, guardrails and evidence"
git rev-parse HEAD
```

## 4. Tag and push your own branch
Example for L05 only (change to your own ID):

```bash
git tag day4-l05-submit
git push origin learner/l05
git push origin refs/tags/day4-l05-submit
```

If the tag already exists, do not force or delete it. Ask the trainer how to submit a correction. Verify the pushed branch and specific tag on GitHub. Do not use --force or push all tags.

## 5. Share the submission
Use the cohort's existing submission form/channel provided by the trainer (no new form link invented). Submit:
- Learner ID and project ID
- Your own branch URL and exact commit SHA
- Specific learner tag (day4-lXX-submit)
- Link/path to completed evidence and golden.jsonl
- Official automated progress (if unlocked), checklist status and blockers
- CI red/green URLs or local test output clearly marked as local

Example: L05 | learner/l05 | day4-l05-submit | <SHA> | <project> | 20 cases, 3 injection | <status> | <evidence link>.

## 6. If Nuvepro blocks push
Use the starter's existing submission utility, from your own repository:

```bash
python tools/make_submission.py --day 4 --learner L05
```

Replace L05 with your own learner ID. Review all warnings and inspect the ZIP for secrets/PII; the utility's scan is not a guarantee. Upload the clean ZIP via the approved cohort submission channel (not the public sessions repository). Preserve your local commit and submit SHA/tag when connectivity returns. Alert the trainer if evaluator checks are still locked.

## 7. Viva (3 minutes)
Open your actual trace, explain one failed case and remediation, show the red-to-green decision, describe how an injected document or disallowed tool is stopped, and state how the risky action requires manager approval.
