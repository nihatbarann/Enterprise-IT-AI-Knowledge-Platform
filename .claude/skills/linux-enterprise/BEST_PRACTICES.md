# Linux Best Practices

- Use supported LTS or enterprise distributions.
- Minimize packages and enabled services.
- Enforce least privilege and controlled sudo.
- Use SSH keys, MFA where supported, and disable direct root login.
- Standardize SELinux/AppArmor policy rather than disabling enforcement.
- Manage configuration through version control and automation.
- Separate data, logs, and operating system capacity where appropriate.
- Monitor inode usage, not only disk percentage.
- Centralize logs, time synchronization, and identity.
- Patch through staged rings and test rollback.
- Validate backups by restoring.
- Use systemd resource controls or cgroups for critical services.
- Document ownership, SLOs, dependencies, and recovery.
