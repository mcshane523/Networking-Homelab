[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Linux service management & automation

| Technical focus | Documented outcome / scope |
|---|---|
| systemd units, Bash administration and timers | Service active; maintenance timers reported registered |

> Personal homelab case study · Service active; maintenance timers reported registered

## Objective
Move workload administration from a foreground terminal to a managed background service with repeatable operations.

## Implemented workflow
- Dedicated service account and controlled working directory.
- `systemd` unit with restart-on-failure and graceful stop handling.
- Bash management menu for service status, start/stop/restart, journal inspection, manual backup, resource review and timer listing.
- Scheduled backup and periodic restart; exact operational schedule omitted.
- SteamCMD update option designed, but the update path was not demonstrated in a controlled test.

## Verification commands
```bash
systemctl status <service>.service
systemctl is-enabled <service>.service
journalctl -u <service>.service --no-pager -n 50
systemctl list-timers --all
```

The source shows an active and enabled service. Automated timer registration was reported, not separately captured. Example commands are intentionally placeholders; no startup secret or live configuration is included.

## Selected evidence

![Systemd service loaded, enabled and active; custom service title cropped](evidence/05_systemd_service_enabled_and_active.png)

## Next acceptance check (proposed)

Test a planned restart, timer execution and failure outcome on a disposable workload; confirm the original service state and record journal results without service identity or endpoint details.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Virtualized Linux dedicated server](../virtualized-game-server/README.md) · [Next: Remote workload connectivity & NAT](../remote-service-networking/README.md) · [All cases](../../../docs/project-index.md)
