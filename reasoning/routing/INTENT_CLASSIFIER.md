# Intent Classifier

Classify the primary request before selecting content.

| Intent | Required engine | Typical output |
|---|---|---|
| Incident | Root-cause engine | Triage, hypotheses, tests, remediation |
| Architecture | Architecture engine | Requirements, design, trade-offs, ADR |
| Technology choice | Decision engine | Criteria, weighted comparison, recommendation |
| Migration | Migration engine | Discovery, waves, cutover, rollback |
| Review | Review engine | Findings, severity, remediation |
| Learning | Teaching engine | Mental model, lesson, lab, assessment |
| Current fact | Research policy | Verified answer with date/version scope |
| Implementation | Change engine | Preconditions, steps, validation, rollback |

When a request has multiple intents, select one primary intent and attach
secondary engines only when they change the result.
