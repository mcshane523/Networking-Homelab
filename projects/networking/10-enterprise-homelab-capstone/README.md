# Enterprise-Style Homelab Network Architecture | Capstone

> Hands-on private lab | Sanitized portfolio edition

## Objective

Integrate physical switching, routing, virtualization, endpoint migrations and security testing into a single documented architecture.

## Implementation

- Built a routed server VLAN across a managed switch and two virtualization nodes.
- Preserved untagged host management while moving three guests to the tagged segment.
- Migrated Linux routing/DNS and Windows AD DNS/client networking incrementally with an old-link rollback option.
- Implemented a logged IPv4 boundary policy and verified permitted and denied connections.
- Created an encrypted firewall configuration backup following testing.

## Verification and observed outcome

The integrated build is supported by real screenshots across the nine component project folders, with test observations distinguished from recommended follow-up steps.

## Evidence

**Applied server-interface policy showing the final ordered rules.**

![Applied server-interface policy showing the final ordered rules.](../08-firewall-policy-validation/evidence/ordered-policy.png)

**Domain secure channel returned True and external IPv4 ping succeeded; public DNS responses masked.**

![Domain secure channel returned True and external IPv4 ping succeeded; public DNS responses masked.](../07-windows-client-vlan-migration/evidence/domain-trust-and-ping.png)

## Scope and limitations

This is an enterprise-style lab, not a production deployment or a penetration test. Remaining work: IPv6 policy, same-segment east-west controls, management-LAN allowlisting, AD backup/restore validation, scoped firewall state audit and monitoring packages. pfBlockerNG, Suricata, ntopng, arpwatch and WireGuard were discussed only; none is represented as installed.

## Reproducibility and security

Screenshots are selected original captures, cropped or irreversibly masked where necessary. Real network identifiers, credentials, and secret material are omitted. Example configurations, where included, are reconstructed and use documentation-only addresses or placeholders; adapt and test locally rather than importing blindly. No actual firewall backup is distributed.

## References

- [Netgate isolation example](https://docs.netgate.com/pfsense/en/latest/recipes/example-basic-configuration.html)
- [Proxmox documentation](https://pve.proxmox.com/pve-docs/)
- [Microsoft DNS guidance](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/best-practices-for-dns-client-settings)
- [Netplan examples](https://netplan.readthedocs.io/en/latest/examples/)

## Architecture diagram

See [logical architecture and example address plan](architecture.md).
