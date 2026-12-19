[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Virtualized Linux dedicated server

| Technical focus | Documented outcome / scope |
|---|---|
| Proxmox, Ubuntu Server, SteamCMD, workload migration | Startup and migrated world load observed |

> Personal homelab case study · Startup and migrated world load observed

## Objective
Host a dedicated game-server workload in an Ubuntu VM, independent of the gaming workstation.

## Implementation
Provisioned a VM (4 vCPU, 8 GiB RAM, 50 GiB disk), installed dependencies and SteamCMD, migrated existing world data using SCP, and configured a dedicated service identity. Enabled guest integration and configured VM start-on-boot.

## Outcome
The dedicated service started and loaded the migrated world. The guest agent was active. Host reboot and automatic VM recovery were not independently tested in the source evidence.

The server identity, world details and current endpoint are omitted from this public narrative.

## Selected evidence

![11 qemu guest agent active](evidence/11_qemu_guest_agent_active.png)


## Additional evidence (historical, public-safe excerpts)

- [VM storage allocation; lab-specific paths omitted by source crop.](evidence/virtual-disk.jpg)
- [Guest memory configured to 8 GiB.](evidence/memory-allocation.jpg)

## Next acceptance check (proposed)

Verify start-on-boot and service readiness during a planned host maintenance exercise, then restore a synthetic copy of workload data to a separate VM.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Next: Linux service management & automation](../systemd-service-automation/README.md) · [All cases](../../../docs/project-index.md)
