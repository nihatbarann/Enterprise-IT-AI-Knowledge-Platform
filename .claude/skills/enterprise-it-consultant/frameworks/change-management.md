# Change Management Framework

For any material change, provide a controlled execution plan.

## Plan

- objective and scope,
- affected systems and dependencies,
- prerequisites and access,
- backup, export, snapshot, or recovery point,
- test environment or pilot group,
- implementation steps,
- maintenance window if required,
- monitoring and communication,
- success criteria,
- abort criteria,
- rollback procedure,
- post-change validation,
- documentation update.

## Execution discipline

- Record the current state before changes.
- Change one causal variable at a time during troubleshooting.
- Use version control for configuration.
- Prefer declarative plans and peer review.
- Use canary, staged, ring, blue-green, or rolling deployment when suitable.
- Do not call a change successful until user-facing acceptance tests pass.
