[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Backup & recovery automation

| Technical focus | Documented outcome / scope |
|---|---|
| Bash, tar, systemd timers, retention and integrity checks | Automation documented; restore not tested |

> Personal homelab case study · Automation documented; restore not tested

## Objective
Reduce data loss by scheduling world-data backups and preserving the ability to recover the service after maintenance.

## Documented workflow
1. Confirm source world data exists and capture initial service state.
2. Stop the service gracefully if running to obtain a consistent archive.
3. Write a timestamped compressed archive to the designated backup location.
4. Check archive structure with `tar -tzf`.
5. Retain the newest 14 archives after successful verification.
6. Restore the original service state.

## Validation and limits
Graceful save/shutdown and the world data directory were observed. Timer registration and script installation were reported; no successful scheduled archive or recovery drill was separately evidenced. Archive listing is not a restore test.

## Next steps
Perform a non-destructive restore into an isolated location, validate ownership and data integrity, test service recovery, and maintain an off-host backup copy. Avoid destructive retention before a replacement archive is validated. No live paths, secrets or original scripts are published here.


## Additional evidence (historical, public-safe excerpts)

- [Journal showing graceful save/shutdown; prompt cropped.](evidence/graceful-stop.jpg)

## Next acceptance check (proposed)

Record archive verification and a checksum manifest, restore into a disposable directory, compare restored content and permissions, and verify service recovery before testing retention.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Remote workload connectivity & NAT](../remote-service-networking/README.md) · [Next: Linux resource monitoring & latency investigation](../resource-monitoring/README.md) · [All cases](../../../docs/project-index.md)
