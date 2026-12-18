# Ubuntu Server deployment on Proxmox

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

Portfolio presentation slide with an embedded original capture of guest integration.

![04 Guest Integration](evidence/04_Guest_Integration.jpg)

[Return to portfolio](../../../README.md)
