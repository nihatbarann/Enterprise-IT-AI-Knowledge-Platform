# Unexpected cloud cost spike

## Metadata

- Asset ID: INC-CLOU-CLOUD_COST_SPIKE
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

Daily or monthly spend rises beyond forecast without planned business growth.

## Impact and risk

Budget overrun and potential compromised or runaway workloads.

## Likely fault domains

Usage growth, idle resources, data transfer, logging/cardinality, autoscaling, pricing change, commitment gap, cryptomining.

## Triage

Confirm amount, start time, services, accounts/projects/subscriptions, regions, tags, and business changes.

## Diagnostic path

Analyze cost and usage dimensions, resource inventory, deployment history, network transfer, observability ingestion, autoscaling, and security events.

## Immediate containment

Apply budgets and guardrails; stop clearly unauthorized resources after preserving evidence; avoid deleting business-critical assets blindly.

## Permanent remediation

Right-size or remove waste, correct scaling/logging/transfer design, purchase commitments only after stable measurement, and remediate compromise.

## Validation

Spend returns to expected unit cost without violating performance or reliability objectives.

## Rollback or recovery

Restore necessary capacity or retention if optimization harms service; reverse commitment only if contract permits.

## Prevention

Anomaly detection, allocation tags, budgets, unit-cost dashboards, deployment cost checks, and ownership.

## Escalation triggers

Evidence of compromise, uncontrolled account creation, or contractual/commitment exposure.
