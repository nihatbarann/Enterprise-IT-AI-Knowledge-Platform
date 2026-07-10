# Virtualization Thinking Model

Analyze four planes:

1. Management plane
2. Compute and scheduling plane
3. Storage plane
4. Network plane

Then check dependencies:

- host hardware and firmware,
- hypervisor version and compatibility,
- cluster quorum and control services,
- datastore or shared storage health,
- virtual networking,
- VM configuration and guest state,
- snapshots, CBT/checkpoints, replication, and backup,
- CPU, memory, NUMA, overcommit, ballooning, swapping, and contention,
- locks, reservations, admission control, and migration prerequisites.

For a VM problem determine whether the fault belongs to the guest, VM
configuration, host, cluster, network, storage, or management plane.
