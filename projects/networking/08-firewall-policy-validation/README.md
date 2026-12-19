[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Stateful Inter-VLAN Firewall Policy & Validation

| Technical focus | Documented outcome / scope |
|---|---|
| Ordered IPv4 rules and monitored deny events | 17 matched deny events; HTTPS management blocked |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Prevent new server-originated IPv4 connections to management services and private networks while retaining necessary services.

## Implementation

- Defined an RFC1918 network alias with all three private IPv4 ranges.
- Applied ordered interface rules allowing gateway echo and DNS to the firewall, then blocking other firewall access and RFC1918 traffic with logging.
- Retained a final IPv4 pass rule for remaining destinations.
- Tested management HTTPS and hypervisor UI from the Windows guest; both TCP attempts failed as intended.
- Filtered firewall logs by guest source and verified explicit blocks for both control objectives.

## Verification and observed outcome

The filtered view contained 17 matched deny events, including repeated attempts to firewall HTTPS and the hypervisor UI, plus private-network ICMP and local UDP traffic. The client still reached the gateway and internet and retained domain trust.

## Evidence

**Final five IPv4 rules in order, including DNS/ICMP exceptions and logged blocks.**

![Final five IPv4 rules in order, including DNS/ICMP exceptions and logged blocks.](evidence/ordered-policy.png)

**Client management-port test: ping succeeds while TCP access fails; address data removed.**

![Client management-port test: ping succeeds while TCP access fails; address data removed.](evidence/blocked-admin-test.png)

**17 matched log entries, showing both intended block rules; timestamps, tracker IDs, source/destination columns removed.**

![17 matched log entries, showing both intended block rules; timestamps, tracker IDs, source/destination columns removed.](evidence/firewall-deny-logs.png)

## Scope and limitations

Scope is new routed IPv4 sessions originating on the server VLAN. Management-initiated flows may be permitted by LAN policy and state tracking; same-VLAN traffic does not traverse pfSense. IPv6 and restrictive egress by service are not validated. Existing states may survive rule edits; test fresh sessions and clear only scoped states if necessary.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Netgate isolation example](https://docs.netgate.com/pfsense/en/latest/recipes/example-basic-configuration.html)
- [Aliases](https://docs.netgate.com/pfsense/en/latest/firewall/aliases.html)
- [Rule configuration](https://docs.netgate.com/pfsense/en/latest/firewall/configure.html)

## Next acceptance check (proposed)

Define the required outbound destinations and test both permitted and denied fresh sessions, including IPv6 separately. Never infer host-to-host isolation from routed firewall evidence. See the [ordered policy](policy.md).

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Windows client VLAN integration](../07-windows-client-vlan-migration/README.md) · [Next: RDP listener recovery](../09-rdp-service-recovery/README.md) · [All cases](../../../docs/project-index.md)
