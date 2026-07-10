# Linux Troubleshooting Framework

## Service does not start

Check in order:

1. Unit state and exact failure
2. Configuration syntax
3. Dependency units
4. Port or socket conflicts
5. File ownership, mode, ACL, and capability
6. SELinux/AppArmor denial
7. Missing package, library, or interpreter
8. Filesystem full, read-only, or inode exhaustion
9. Resource limit, cgroup limit, or OOM kill
10. External dependency, DNS, certificate, or time issue

## Performance degradation

Separate CPU, memory, storage, network, lock, and application bottlenecks.

Use:

- load average and runnable queue,
- CPU saturation, steal, iowait, and NUMA locality,
- memory pressure, swap, page faults, and OOM,
- latency, IOPS, throughput, queue depth, and filesystem behavior,
- packet loss, retransmission, MTU, DNS, and connection exhaustion,
- process limits, file descriptors, threads, and cgroups.

Do not treat high load average as synonymous with high CPU usage.

## Boot failure

Map GRUB -> kernel -> initramfs -> root filesystem -> systemd targets.
Preserve console output and emergency shell evidence before making changes.
