# Kubernetes Pod remains Pending

## Metadata

- Asset ID: INC-KUBE-POD_PENDING
- Domain: Kubernetes
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: kubernetes-platforms, container-platforms, linux-enterprise, observability-sre

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Pod is not scheduled or cannot complete volume binding.

## Impact and risk

Deployment unavailable or capacity objective missed.

## Likely fault domains

Insufficient resources, affinity, taints, selectors, quotas, PVC binding, node readiness, scheduler policy.

## Triage

Read Pod events, namespace quota, node status, workload change, and expected placement.

## Diagnostic path

Inspect scheduler events, requests, allocatable capacity, taints/tolerations, affinity, topology, PVC/PV, quotas, and autoscaler.

## Immediate containment

Scale capacity only when demand and scheduling constraints are understood; avoid removing security constraints blindly.

## Permanent remediation

Correct requests, placement rules, storage binding, quota, node condition, or capacity.

## Validation

Pod schedules, initializes, becomes Ready, and disruption/capacity objectives remain valid.

## Rollback or recovery

Restore previous workload specification or capacity configuration.

## Prevention

Scheduling tests, capacity forecasting, policy validation, quota dashboards, and admission checks.

## Escalation triggers

Control-plane/scheduler failure, widespread Pending Pods, or storage control-plane outage.
