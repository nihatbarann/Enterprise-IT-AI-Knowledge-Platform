# Linux service fails to start

## Metadata

- Asset ID: INC-LINU-LINUX_SERVICE_START_FAILURE
- Domain: Linux
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: linux-enterprise, observability-sre

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Service is inactive or repeatedly restarts; clients receive connection refused.

## Impact and risk

Loss of application availability; repeated restart may hide logs or amplify load.

## Likely fault domains

systemd unit, configuration, dependency, port conflict, permissions, MAC policy, storage, resource limits.

## Triage

Confirm scope, exact unit state, timestamp, recent change, and user-facing impact.

## Diagnostic path

Inspect `systemctl status`, `journalctl -u`, configuration validation, dependency units, listening sockets, filesystem state, SELinux/AppArmor events, and OOM evidence.

## Immediate containment

Stop restart storms if they threaten the host; preserve logs; restore last known-good configuration when justified.

## Permanent remediation

Correct the proven configuration, dependency, permission, policy, resource, or storage cause; manage the change through version control.

## Validation

Service remains active, expected port listens, health check passes, and client transaction succeeds.

## Rollback or recovery

Restore prior configuration or package version; revert unit override; recover filesystem or capacity.

## Prevention

Configuration testing in CI, monitored restart counts, capacity alerts, controlled deployments, and documented ownership.

## Escalation triggers

Kernel panic, data corruption, security denial of unknown origin, repeated host-wide failures.
