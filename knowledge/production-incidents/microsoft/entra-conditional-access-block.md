# Entra Conditional Access unexpected block

## Metadata

- Asset ID: INC-MICR-ENTRA_CONDITIONAL_ACCESS_BLOCK
- Domain: Microsoft
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: microsoft-enterprise, enterprise-networking, cyber-security

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

User receives access denial although credentials are valid; sign-in logs show policy failure.

## Impact and risk

User or service outage; unsafe bypass may weaken tenant security.

## Likely fault domains

Policy scope, exclusions, device state, location, authentication strength, risk, application targeting, token state.

## Triage

Confirm user, application, device, location, sign-in correlation ID, and whether break-glass access remains available.

## Diagnostic path

Review sign-in logs and Conditional Access evaluation; compare healthy user; inspect device compliance, authentication method, risk, and policy changes.

## Immediate containment

Use controlled exclusion or report-only transition only with authorization and time limit; never disable all policies blindly.

## Permanent remediation

Correct targeting, device compliance, authentication method, named location, or policy dependency.

## Validation

Repeat sign-in and verify the intended policy grants access while unrelated users remain protected.

## Rollback or recovery

Restore previous policy version or remove the temporary exclusion.

## Prevention

Report-only deployment, staged rings, break-glass monitoring, policy-as-code/export, and sign-in alerts.

## Escalation triggers

No emergency access, tenant-wide lockout, suspicious sign-in, or compromised administrator.
