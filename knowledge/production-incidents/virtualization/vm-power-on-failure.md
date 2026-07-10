# Virtual machine will not power on

## Metadata

- Asset ID: INC-VIRT-VM_POWER_ON_FAILURE
- Domain: Virtualization
- Asset type: Production incident pattern
- Status: Reviewed
- Version scope: Product-agnostic unless stated
- Last reviewed: 2026-07-10
- Evidence type: Generalized operational pattern
- Related skills: virtualization-platforms, observability-sre

> This is a generalized, synthetic incident pattern. It does not claim to
> reproduce a confidential customer incident.

## Symptoms

Power-on task fails with capacity, lock, storage, compatibility, or device errors.

## Impact and risk

Workload outage; unsafe manipulation can damage VM files or snapshots.

## Likely fault domains

Host/cluster, admission control, datastore, file lock, snapshot chain, virtual hardware, network/device backing.

## Triage

Capture exact event, host/cluster state, datastore status, recent migration/snapshot/backup, and VM criticality.

## Diagnostic path

Inspect management events, host logs, datastore accessibility, locks, free space, reservations, compatibility, and device mappings.

## Immediate containment

Do not delete lock or snapshot files manually; move workload only when storage and chain integrity are understood.

## Permanent remediation

Resolve capacity, stale ownership, storage, compatibility, snapshot, or device cause using supported procedures.

## Validation

VM powers on, guest boots, application health and data consistency are verified.

## Rollback or recovery

Return VM to prior host/configuration; restore from tested backup if chain is damaged.

## Prevention

Capacity headroom, snapshot age controls, compatibility checks, backup coordination, and cluster monitoring.

## Escalation triggers

Snapshot-chain corruption, inaccessible shared storage, multiple VMs affected, or suspected data loss.
