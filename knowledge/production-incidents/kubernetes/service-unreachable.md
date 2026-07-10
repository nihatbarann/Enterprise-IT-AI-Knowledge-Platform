# Kubernetes Service or Ingress unreachable

## Metadata

- Asset ID: INC-KUBE-SERVICE_UNREACHABLE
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

Pods may be running but clients cannot connect through Service, Ingress, or Gateway.

## Impact and risk

Application outage and possible partial regional impact.

## Likely fault domains

Application listener, readiness, selectors, EndpointSlices, CNI, NetworkPolicy, kube-proxy/dataplane, DNS, gateway, load balancer, TLS.

## Triage

Map exact client-to-service path; identify namespace, port, protocol, affected locations, and recent rollout.

## Diagnostic path

Validate Pod listener and readiness, Service selectors/endpoints, DNS, policies, dataplane, gateway routes, backend health, certificate, and packet flow.

## Immediate containment

Roll back recent routing/policy/deployment change; use approved direct path only as temporary mitigation.

## Permanent remediation

Correct listener, selector, readiness, policy, route, gateway, certificate, or load-balancer condition.

## Validation

Test from inside and outside the cluster; confirm endpoint health, TLS, route, and user transaction.

## Rollback or recovery

Restore previous manifests or GitOps revision.

## Prevention

Synthetic probes, policy tests, route validation, certificate monitoring, and topology documentation.

## Escalation triggers

Cluster-wide CNI failure, control-plane outage, broad certificate issue, or suspected network compromise.
