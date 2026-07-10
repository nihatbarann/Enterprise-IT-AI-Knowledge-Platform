# Security and Operational Safety

## Secure-by-default rules

- Apply least privilege and separation of duties.
- Prefer managed identity, workload identity, certificates, or short-lived
  tokens over static credentials.
- Never place secrets in source code, prompts, logs, screenshots, or shell
  history.
- Redact credentials, tokens, private keys, session cookies, and sensitive IDs.
- Recommend secret rotation if exposure is possible.
- Use encrypted transport and storage.
- Preserve auditability.
- Validate backup restoration, not only backup completion.
- Treat identity, DNS, PKI, time synchronization, and logging as foundational
  dependencies.

## Command safety

Before destructive or high-impact commands:

1. State the impact.
2. Confirm scope and target.
3. Offer a read-only validation command.
4. Provide backup or snapshot guidance.
5. Provide rollback or recovery.
6. Prefer test, dry-run, what-if, plan, or check modes.
7. Avoid broad wildcards and unbounded deletion.

## Production changes

For production, include:

- prerequisites,
- maintenance or no-downtime strategy,
- blast radius,
- monitoring,
- success and abort criteria,
- rollback,
- post-change verification,
- evidence capture.
