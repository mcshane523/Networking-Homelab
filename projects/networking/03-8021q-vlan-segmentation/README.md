# 802.1Q VLAN Segmentation

> Hands-on private lab | Sanitized portfolio edition

## Objective

Create a tagged server broadcast domain using a physical managed switch and the firewall router.

## Implementation

- Enabled 802.1Q VLAN mode; kept the existing untagged management VLAN.
- Defined a server VLAN and tagged the uplink plus two hypervisor-facing ports.
- Corrected an initial access-port configuration so hypervisors could retain untagged management and carry tagged guest traffic simultaneously.
- Created and enabled a matching VLAN subinterface on the firewall, using a static IPv4 gateway.
- Added a temporary connectivity rule for staged migration; replaced it in the firewall policy project.

## Verification and observed outcome

The switch displayed the intended VLAN membership and pfSense reported the interface applied. Guest gateway and external pings subsequently succeeded.

## Evidence

**802.1Q table: native/untagged VLAN and tagged server VLAN on the uplink and hypervisor ports.**

![802.1Q table: native/untagged VLAN and tagged server VLAN on the uplink and hypervisor ports.](evidence/switch-vlan-membership.png)

**Firewall reports that the new VLAN interface configuration was applied.**

![Firewall reports that the new VLAN interface configuration was applied.](evidence/interface-applied.png)

## Scope and limitations

VLAN membership creates Layer 2 separation but does not itself enforce Layer 3 access policy. PVIDs were intended to remain on the native VLAN; no individual PVID screenshot is asserted here.

## Reproducibility and security

Screenshots are selected original captures, cropped or irreversibly masked where necessary. Real network identifiers, credentials, and secret material are omitted. Example configurations, where included, are reconstructed and use documentation-only addresses or placeholders; adapt and test locally rather than importing blindly. No actual firewall backup is distributed.

## References

- [Netgate documentation](https://docs.netgate.com/pfsense/en/latest/)
- [TP-Link support](https://www.tp-link.com/support/)
