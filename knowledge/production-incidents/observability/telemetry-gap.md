# Critical telemetry gap during incident

## Metadata

- Asset ID: INC-OBSE-TELEMETRY_GAP
- Domain: Observability
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: observability-sre

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Metrics, logs, or traces are missing exactly when service degrades.

## Impact and risk

Delayed diagnosis and unreliable incident decisions.

## Likely fault domains

Instrumentation, collector, network, authentication, backpressure, cardinality, storage, sampling, time, retention.

## Triage

Identify missing signal, services, time range, collector path, recent config change, and whether raw local evidence remains.

## Diagnostic path

Trace instrumentation to collector, queue, exporter, network, ingestion, schema, storage, and query; inspect dropped-data metrics.

## Immediate containment

Preserve local logs and snapshots; reduce noncritical telemetry load; increase queue/storage carefully.

## Permanent remediation

Correct instrumentation/export/authentication/capacity/sampling cause and backfill only where supported.

## Validation

Known test signal appears end to end with correct timestamp and labels; alert and dashboard consume it.

## Rollback or recovery

Restore previous collector/configuration and sampling policy.

## Prevention

Telemetry SLOs, collector self-monitoring, cardinality budgets, synthetic canaries, and resilient buffering.

## Escalation triggers

Audit/security logs affected, data-loss obligations, or organization-wide observability outage.
