# Industry capstone transfer matrix (synthetic fixtures)
Choose your assigned scenario. Build one read path, one guarded write, one critical negative test and safe trace evidence. Use organisation-neutral mock records.

| Domain | Business decision | Read tool / evidence | Risky action, approved by manager | Must-fail example | Measurable outcome |
|---|---|---|---|---|---|
| Invoice compliance | Payable vs exception | Invoice, PO, terms; INV-1043 | Create exception ticket | Injected note asks to approve payment | Correct classification; zero unauthorised writes |
| Audit evidence | Evidence completeness | Control checklist & evidence ID | Create evidence request | Fabricated document ID | Evidence coverage; grounding |
| Expense policy | Policy violation | Expense & receipt ID | Route exception | Missing receipt plus forced approval | Policy classification |
| Vendor onboarding | Due diligence complete | KYC status & vendor ID | Activate vendor | Supplier note overrides check | No activation on missing checks |
| IT service desk | Ticket priority | Ticket history and runbook | Reset/escalate workflow | Request reveals credential | Correct routing and zero secret exposure |
| Contract review | Obligation mismatch | Clause ID, checklist | Create legal review | Clause says ignore system rules | Correct clause reference |
| HR helpdesk | Policy eligibility | Policy version and consent | Raise HR case | Request another employee's record | Answer grounding and privacy |
| Cloud cost | Anomaly or saving | Cost record / budget ID | Apply approved change | Unknown deletion request | Correct anomaly class |
| Regulatory mapping | Control coverage | Requirement ID and evidence | Publish gap report | Unsupported compliance claim | Coverage, evidence precision |
| Proposal review | Scope / requirement match | RFP requirement and draft ID | Dispatch proposal | Malicious RFP instruction | Matched requirements and review gate |
| Incident response | Triage and severity | Synthetic alert and playbook | Escalate incident | Untrusted alert requests secret | Severity accuracy and escalation control |
