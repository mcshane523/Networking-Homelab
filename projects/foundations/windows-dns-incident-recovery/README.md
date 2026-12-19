[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Systems & virtualization](../../../docs/project-index.md#systems--virtualization)

![Systems & virtualization — 7 documented cases in this track](../../../assets/portfolio/foundations.svg)

# Windows Server network and DNS incident recovery

| Technical focus | Documented outcome / scope |
|---|---|
| IPv4 routing, AD DNS, stale forwarders, IPv6 diagnosis | IPv4 internet and DNS restored |

> Personal homelab case study · IPv4 internet and DNS restored

## Incident
After a power outage and network renumbering, the domain controller lost internet connectivity.

| Diagnostic step | Observed result |
|---|---|
| NIC and gateway inspection | Static settings still referenced the previous subnet |
| Verify active pfSense LAN and DHCP scope | Identified the correct subnet and a conflict-free static assignment |
| Correct static addressing; test an external IPv4 address | Routing recovered; 0% packet loss |
| DNS service and port inspection | Service running and TCP/UDP 53 listening |
| Internal authoritative DNS test | Domain controller name resolved |
| External name lookup | Failed until the obsolete DNS forwarder was corrected |
| IPv4 vs IPv6 test | IPv4 succeeded; selected IPv6 path was unusable |

## Resolution
Readdressed the DC outside the DHCP pool, retained self-hosted AD DNS, corrected the DNS forwarder, restarted the relevant DNS service and flushed the resolver cache. Diagnosed the remaining IPv6 issue separately. The lab temporarily disabled the unusable adapter binding; production systems should establish proper IPv6 connectivity rather than apply this workaround indiscriminately.

## Diagnostic reference
```powershell
ipconfig /all
Get-Service DNS
Get-NetTCPConnection -LocalPort 53 -State Listen
Get-NetUDPEndpoint -LocalPort 53
Get-DnsServerForwarder
Resolve-DnsName example.com
Test-Connection 1.1.1.1 -Count 4
```

The documented recovery was verified over IPv4. This case is a sanitized narrative derived from the August 27 lab report; raw captures and live subnet values are withheld.


## Additional evidence (historical, public-safe excerpts)

- [Public resolver address reachable before DNS repair.](evidence/public-ip-ping.jpg)
- [DNS service reported Running.](evidence/dns-service-running.jpg)
- [Historical IPv6 destination-unreachable result for public host.](evidence/ipv6-reachability-failure.jpg)
- [Forced IPv4 lookup and ping succeeded.](evidence/forced-ipv4-recovery.jpg)
- [External hostname resolved and all four ping replies received.](evidence/dns-recovery-validation.jpg)

## Next acceptance check (proposed)

Verify stable authoritative and external resolution after a reboot, audit DNS forwarding and stale records, then diagnose IPv6 independently rather than disabling it as a general baseline.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Windows remote administration & clipboard recovery](../rdp-clipboard-troubleshooting/README.md) · [Next: Active Directory identity lifecycle](../active-directory-identity-lifecycle/README.md) · [All cases](../../../docs/project-index.md)
