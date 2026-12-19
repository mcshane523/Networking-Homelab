# Logical architecture (sanitized)

```mermaid
flowchart TD
    WAN[Internet] --> FW[pfSense firewall]
    FW -->|Native management + tagged server VLAN| SW[Managed switch]
    SW --> A[Hypervisor A]
    SW --> B[Hypervisor B]
    A --> U[Linux server]
    A --> D[AD DS and DNS]
    B --> C[Domain client]
    M[Trusted management workstation] --> SW
    C -. Internal DNS and domain trust .-> D
```

| Zone | Illustrative subnet | Example entities |
|---|---|---|
| Management | 192.0.2.0/24 | Router .1; hypervisors .11/.12; admin workstation .30 |
| Server | 198.51.100.0/24 | Router .1; Linux .21; DC .22; client .23 |

Addresses are RFC 5737 documentation examples, not real private network ranges. Live deployment uses RFC1918 networks; the RFC1918 block policy would not match these documentation examples. This diagram abstracts the physical topology and omits public addressing, credentials, hostnames, and exact hardware IDs.

## Boundary

New server-originated IPv4 access to management/private networks is blocked except explicit firewall DNS/echo. Management-initiated SSH/RDP is permitted by the existing LAN policy. Same-VLAN guest traffic is not isolated by router rules.

## Trust boundaries and dependencies

| Boundary | Required relationship | Failure or residual risk |
|---|---|---|
| WAN → edge | Stateful inbound filtering; any workload forwarding must be specifically authorized | Historic empty-forward table is not current state |
| Management → guests | Approved administration only; preserve console recovery | Existing management rules are broader than a scoped source allowlist |
| Server VLAN → management/private | Block new routed IPv4 flows except documented gateway DNS/ICMP | Same-segment traffic and IPv6 require separate controls |
| Windows client → domain controller | AD-integrated DNS and existing secure channel | DNS and controller availability are shared dependencies |
| Hypervisor cluster | Management network and quorum | Two nodes are not redundant storage or automatic recovery |

The routed policy applies to new state initiation. Test each boundary from the correct source, with fresh sessions, and record the applicable IP version. Keep an out-of-band recovery path before changing management networking.
