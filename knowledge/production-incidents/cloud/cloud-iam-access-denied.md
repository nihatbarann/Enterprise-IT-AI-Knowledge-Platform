# Cloud IAM access denied

## Metadata

- Asset ID: INC-CLOU-CLOUD_IAM_ACCESS_DENIED
- Domain: Cloud
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: cloud-architecture-finops, azure-cloud, aws-cloud, gcp-cloud

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Authorized user or workload receives AccessDenied or permission denied.

## Impact and risk

Operational blockage; excessive workaround can create privilege escalation.

## Likely fault domains

Identity, token, role assignment, resource policy, organization guardrail, condition, boundary, KMS/key policy, propagation.

## Triage

Identify principal, resource, action, account/project/subscription, timestamp, and correlation/request ID.

## Diagnostic path

Evaluate effective policy layers, token claims, role scope, organization policy/SCP, resource policy, deny conditions, key policy, and audit logs.

## Immediate containment

Do not grant broad administrator access; use temporary scoped access only with approval.

## Permanent remediation

Correct the narrow policy, trust, role assignment, condition, or workload identity configuration.

## Validation

Principal performs only the required action; negative authorization tests still fail.

## Rollback or recovery

Revert policy commit or remove temporary assignment.

## Prevention

Policy-as-code, access reviews, short-lived identities, authorization tests, and audit alerts.

## Escalation triggers

Root/owner lockout, suspected key compromise, cross-tenant breach, or organization-wide deny.
