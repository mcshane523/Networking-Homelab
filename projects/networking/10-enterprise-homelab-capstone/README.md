[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Enterprise-Style Homelab Network Architecture | Capstone

| Technical focus | Documented outcome / scope |
|---|---|
| Cross-platform integration and acceptance testing | IPv4 boundary validated; IPv6 not verified |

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

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Netgate isolation example](https://docs.netgate.com/pfsense/en/latest/recipes/example-basic-configuration.html)
- [Proxmox documentation](https://pve.proxmox.com/pve-docs/)
- [Microsoft DNS guidance](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/best-practices-for-dns-client-settings)
- [Netplan examples](https://netplan.readthedocs.io/en/latest/examples/)

## Architecture diagram

See [logical architecture and example address plan](architecture.md).

## Next acceptance check (proposed)

Use the [acceptance matrix](acceptance-tests.md) to track the remaining assertions: IPv6 policy, same-segment access, management source restrictions and a non-destructive recovery drill. Do not reuse historical results as current measurements.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: RDP listener recovery](../09-rdp-service-recovery/README.md) · [Next: Cisco IOS routing and switching practice](../cisco-routing-switching-practice/README.md) · [All cases](../../../docs/project-index.md)
