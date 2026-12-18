# Validation and evidence register

| Finding | Documented result | Limit |
|---|---|---|
| Two-node cluster | Quorum reported and both nodes reachable | No HA/failover test |
| Perimeter | HTTPS administration, WAN baseline without pass rules, encrypted backup reported | No external audit or restore |
| SSH | Key-only authentication and successful console | No brute-force test |
| VLAN migration | Linux and domain endpoints reached gateway and external IPv4; domain secure channel True | IPv6 and same-VLAN isolation not validated |
| Firewall | 17 matched deny events; management HTTPS and hypervisor TCP tests failed as intended | Includes retries; not an attack count; broad remaining IPv4 egress |
| AD and GPO | Domain diagnostics and configured firewall profile verified | No full compliance or replication audit |
| RDP | Listener/TCP recovery and clipboard test | Not an Internet exposure |
| DNS incident | IPv4 routing and external name resolution restored | IPv6 path not repaired |
| Linux workload | Enabled, active systemd service; remote connection reported | Host reboot, sustained load and controlled update not demonstrated |
| Backup automation | Installed workflow/timer reported, graceful shutdown documented | Successful scheduled archive and restore not evidenced |
| Inventory app | Automated tests recorded in project test output | UI live-environment integration not claimed |

Each named networking case is part of a shared implementation initiative. Foundational and later workload cases document different phases, not 22 independent deployments. A historical blank port-forward table is not today's live policy.

## Pending work
IPv6 routing and security; same-VLAN microsegmentation; scoped management allowlists; AD-aware backup/restore; independent recovery drill; off-host backup; controlled service updates; monitoring trends, not snapshots. Security add-ons such as Suricata, pfBlockerNG, WireGuard, ntopng and arpwatch were discussed but not documented as installed.

No employer or customer records are included. The original private materials remain with the owner.
