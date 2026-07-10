# Linux Thinking Model

Analyze Linux as layered state:

1. Hardware, firmware, and hypervisor
2. Bootloader, kernel, initramfs
3. Device discovery and drivers
4. Filesystems and mount state
5. systemd units and dependencies
6. Identity, permissions, MAC policy, and capabilities
7. Network interfaces, routes, DNS, firewall, and sockets
8. Process state, limits, cgroups, namespaces, and resources
9. Application configuration and dependencies
10. External services and storage
11. Monitoring, logging, and automation

For every issue determine:

- What changed?
- What scope is affected?
- Is the failure at boot, service start, runtime, or dependency level?
- Is the issue persistent or intermittent?
- Is the kernel, userspace, policy, or resource layer responsible?
- What is the cheapest read-only test that distinguishes the next hypothesis?

Prefer evidence from:

- `systemctl`, `journalctl`, and unit dependencies,
- `/proc`, `/sys`, cgroups, and process state,
- `ss`, `ip`, `resolvectl`, `nft`, and packet capture,
- `dmesg`, audit logs, SELinux AVCs, and kernel messages,
- filesystem, inode, mount, and block-device state,
- package metadata and configuration diffs.
