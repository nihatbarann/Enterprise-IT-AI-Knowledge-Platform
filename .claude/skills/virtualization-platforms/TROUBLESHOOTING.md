# Virtualization Troubleshooting Framework

## VM will not power on

Check:

1. Exact task or event error
2. Host and cluster state
3. Datastore accessibility and free space
4. VM file locks
5. Snapshot or chain integrity
6. CPU/memory reservation and admission control
7. Network or device backing
8. Compatibility and virtual hardware
9. Management agent state
10. Guest-specific boot issues

## Performance issue

Separate:

- guest OS bottleneck,
- CPU ready or scheduling contention,
- memory ballooning/swapping,
- NUMA mismatch,
- datastore latency and queueing,
- network drops or uplink saturation,
- snapshot overhead,
- backup or replication load.

## Migration failure

Validate compatibility, network reachability, storage path, permissions,
encryption, CPU mode, target capacity, and active VM devices.
