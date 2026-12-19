[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Ubuntu Server Network Migration

| Technical focus | Documented outcome / scope |
|---|---|
| Static IPv4, route and DNS troubleshooting, Netplan | IPv4 4/4 replies after cutover |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Move a Linux VM to a static address on the server VLAN without losing remote administration.

## Implementation

- Added a tagged guest interface alongside the existing NIC; tested the new gateway from the new source address.
- Diagnosed an initial internet failure as missing routing; validated a temporary route before setting persistent Netplan routes.
- Diagnosed DNS failure using resolvectl and set gateway DNS plus a route-only catch-all domain.
- Corrected YAML indentation and validated using netplan generate and netplan try.
- Rebooted and verified persistent IP, default route and DNS; tested SSH from a management workstation before disconnecting the original virtual NIC.
- Rechecked routing, internet ping and DNS after disconnect.

## Verification and observed outcome

Gateway ping, internet ping (4/4, 0% loss), DNS response via the new NIC and an existing LAN-to-guest SSH session were observed. A later nested SSH test authenticated locally; it was not an independent workstation reconnection.

## Evidence

**Netplan trial accepted; shell identity removed.**

![Netplan trial accepted; shell identity removed.](evidence/netplan-accepted.png)

**After old adapter disconnect, IPv4 ping reports 4/4 replies and 0% loss.**

![After old adapter disconnect, IPv4 ping reports 4/4 replies and 0% loss.](evidence/post-cutover-packet-test.png)

**Post-cutover DNS responses received through the new NIC; resolver addresses and shell identity removed.**

![Post-cutover DNS responses received through the new NIC; resolver addresses and shell identity removed.](evidence/post-cutover-dns.png)

## Scope and limitations

The reboot verification preceded old NIC disconnection. A post-disconnect reboot and scheduled backup dependency audit were not demonstrated. Old NIC retained in disconnected state for recovery.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Netplan examples](https://netplan.readthedocs.io/en/latest/examples/)
- [Netplan trial configuration](https://netplan.readthedocs.io/en/latest/netplan-try/)

## Next acceptance check (proposed)

Test the intended IPv4 and DNS paths from the guest and the approved administrator client after reconnect and reboot; maintain console recovery. See the [Netplan example](90-servers-vlan.example.yaml) and [validation checklist](validation.md).

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Proxmox virtual networking](../04-proxmox-virtual-networking/README.md) · [Next: Active Directory DNS migration](../06-active-directory-dns-migration/README.md) · [All cases](../../../docs/project-index.md)
