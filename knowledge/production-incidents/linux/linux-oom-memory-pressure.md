# Linux host memory pressure and OOM

## Metadata

- Asset ID: INC-LINU-LINUX_OOM_MEMORY_PRESSURE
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

Latency rises, processes are killed, kernel logs show OOM, swap or memory pressure increases.

## Impact and risk

Service interruption, cascading retries, potential node instability.

## Likely fault domains

Application leak, incorrect limits, workload surge, cache growth, overcommit, kernel memory, container limits.

## Triage

Identify killed process, affected scope, workload change, memory trend, and whether data integrity is at risk.

## Diagnostic path

Correlate `dmesg`/journal OOM records, `/proc`, cgroup metrics, RSS, page faults, swap, PSI, process limits, and deployment history.

## Immediate containment

Reduce traffic or concurrency; restart only the leaking component if safe; prevent uncontrolled retry storms.

## Permanent remediation

Fix leak or sizing; set measured limits; tune concurrency/cache; add capacity; correct cgroup or orchestration requests.

## Validation

Sustained workload passes without OOM; latency and pressure metrics return to objective.

## Rollback or recovery

Roll back release or configuration; restore prior limits; fail over workload.

## Prevention

Memory SLOs, leak tests, capacity forecasting, pressure alerts, safe limits, and load testing.

## Escalation triggers

Host remains unstable, kernel memory grows, multiple critical services are killed.
