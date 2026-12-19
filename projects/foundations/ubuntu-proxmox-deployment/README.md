[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Systems & virtualization](../../../docs/project-index.md#systems--virtualization)

![Systems & virtualization — 7 documented cases in this track](../../../assets/portfolio/foundations.svg)

# Ubuntu Server deployment on Proxmox

| Technical focus | Documented outcome / scope |
|---|---|
| KVM/QEMU, Ubuntu, SSH, QEMU Guest Agent | Guest installed and agent integration validated |

> Personal homelab case study · Guest installed and agent integration validated

## Objective
Convert dedicated hardware into an always-on virtualization platform and provision a Linux server independent of the workstation.

## Implementation
- Installed Proxmox VE and provisioned an Ubuntu Server VM with virtual CPU, RAM, storage and bridged networking.
- Installed Ubuntu Server, configured SSH for local administration, and enabled the QEMU Guest Agent.
- Verified operational state through guest agent integration and Proxmox resource views.

## Reproduce in an authorized lab
Install Ubuntu from validated media, confirm connectivity, install the guest agent, enable the guest-agent option on the VM, then verify its service state:

```bash
sudo apt update
sudo apt install qemu-guest-agent
sudo systemctl enable --now qemu-guest-agent
systemctl status qemu-guest-agent
```

Check SSH policy and host keys; do not expose management ports on WAN.

## Scope
This deployment demonstrated provisioning and remote administration, not benchmarked performance or production HA.

## Selected evidence

Original guest-agent status excerpt cropped from the historical presentation to remove lab identifiers.

![Original guest-agent status showing active and running](evidence/04_Guest_Integration.jpg)

## Next acceptance check (proposed)

Verify guest agent state after a planned guest reboot, check SSH host-key verification and document successful restore of a disposable VM before claiming recovery capability.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Infrastructure build & Proxmox cluster](../pfsense-proxmox-cluster/README.md) · [Next: Windows Server 2025 · Active Directory & DNS](../windows-server-ad-dns/README.md) · [All cases](../../../docs/project-index.md)
