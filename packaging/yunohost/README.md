# YunoHost packaging plan

This directory will contain the YunoHost package manifest, install/remove/upgrade/backup/restore scripts, systemd unit template, and NGINX configuration.

Packaging acceptance criteria:
- Dedicated unprivileged service account.
- ARM64-compatible Python dependencies.
- Reproducible frontend build.
- YunoHost SSO/LDAP integration.
- Persistent data under `/var`.
- Secret-safe backup and restore behavior.
- Upgrade rollback strategy and clean uninstall.
