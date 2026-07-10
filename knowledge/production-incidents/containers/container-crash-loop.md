# Container repeatedly exits

## Metadata

- Asset ID: INC-CONT-CONTAINER_CRASH_LOOP
- Domain: Containers
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: container-platforms, linux-enterprise

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Container restarts or exits immediately; orchestration reports repeated failures.

## Impact and risk

Service outage and possible log or dependency amplification.

## Likely fault domains

Entrypoint, command, missing config/secret, permission, architecture, dependency, signal, health check, resource limit.

## Triage

Capture exit code, current/previous logs, image digest, configuration, and deployment change.

## Diagnostic path

Inspect image metadata, command, environment, mounted files, permissions, architecture, dependency reachability, signals, and OOM state.

## Immediate containment

Pause rollout or restore previous image/configuration; prevent unbounded retries.

## Permanent remediation

Correct image, startup command, configuration, permissions, dependency, or resource cause and rebuild immutably.

## Validation

Container remains healthy under representative traffic; readiness and business transaction succeed.

## Rollback or recovery

Roll back image digest or configuration; restore previous deployment revision.

## Prevention

Startup tests, immutable releases, non-root permission tests, resource testing, and meaningful probes.

## Escalation triggers

Unknown image provenance, secret exposure, broad node runtime failures, or data corruption.
