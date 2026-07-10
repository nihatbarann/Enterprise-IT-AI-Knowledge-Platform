# Suspected compromised identity

## Metadata

- Asset ID: INC-SECU-COMPROMISED_ACCOUNT
- Domain: Security
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: cyber-security, microsoft-enterprise, cloud skills

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Impossible travel, unfamiliar MFA, token use, privilege change, or suspicious resource access.

## Impact and risk

Unauthorized access, data exposure, persistence, and lateral movement.

## Likely fault domains

Credential theft, session/token theft, OAuth consent, malicious app, endpoint compromise, social engineering.

## Triage

Establish identity, privileges, active sessions, affected resources, timeline, and business impact; preserve audit evidence.

## Diagnostic path

Review sign-in and audit logs, token/session activity, MFA changes, app consent, mailbox rules, endpoint alerts, privilege changes, and accessed data.

## Immediate containment

Disable or restrict the account as appropriate, revoke sessions/tokens, block malicious app, isolate endpoint, and protect logs.

## Permanent remediation

Reset authentication methods, rotate secrets, remove persistence, remediate endpoint, review permissions, and monitor re-entry.

## Validation

Known-good user regains controlled access; sessions and malicious persistence are removed; negative tests pass.

## Rollback or recovery

Restore legitimate configuration and access from documented baseline; maintain emergency access.

## Prevention

Phishing-resistant MFA, PAM/PIM, consent governance, session controls, detections, and user training.

## Escalation triggers

Privileged or break-glass account, regulated data exposure, active attacker, or multi-user compromise.
