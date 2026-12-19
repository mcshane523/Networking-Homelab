[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Proxmox Dual-Node Virtual Network Architecture

| Technical focus | Documented outcome / scope |
|---|---|
| VLAN-aware Linux bridges and tagged vNICs | Both nodes configured and guest paths tested |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Carry isolated guest traffic over shared physical links without migrating hypervisor management.

## Implementation

- Enabled VLAN awareness on the Linux bridge of each Proxmox node.
- Kept each hypervisor management address on the existing untagged network.
- Attached a second virtual NIC with the server VLAN tag to guest VMs for staged migrations.
- Verified host connectivity and guest VLAN forwarding; the Ubuntu guest old link was disconnected after testing.

## Verification and observed outcome

Both bridge settings are captured. Guest traffic on both nodes was later validated by gateway tests and the Windows client-to-domain-controller DNS query.

## Evidence

**Node A bridge has VLAN awareness enabled; management addresses masked.**

![Node A bridge has VLAN awareness enabled; management addresses masked.](evidence/node-a-vlan-aware.png)

**Node B bridge has VLAN awareness enabled; address fields masked.**

![Node B bridge has VLAN awareness enabled; address fields masked.](evidence/node-b-vlan-aware.png)

**Guest network devices: one untagged, one tagged; hardware addresses masked.**

![Guest network devices: one untagged, one tagged; hardware addresses masked.](evidence/guest-tag.png)

## Scope and limitations

This is a two-node virtual networking design, not a claim of HA, live migration, redundant switches, or cluster failover testing. Guest NIC MACs and management addresses are removed.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Proxmox administration guide](https://pve.proxmox.com/pve-docs/)

## Next acceptance check (proposed)

Capture `bridge vlan show` on each host, compare intended tag membership, test management and guest connectivity, and restore the prior bridge configuration from local console if management fails. See the [example bridge fragment](bridge.example.conf).

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: 802.1Q VLAN segmentation](../03-8021q-vlan-segmentation/README.md) · [Next: Ubuntu network migration](../05-ubuntu-network-migration/README.md) · [All cases](../../../docs/project-index.md)
