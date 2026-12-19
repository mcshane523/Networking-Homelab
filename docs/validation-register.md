# Validation and evidence register

[Portfolio](../README.md) · [Project index](project-index.md) · [Skills map](skills-map.md)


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

Each named networking case is part of a shared implementation initiative. Foundational and later workload cases document different phases, not independent deployments. A historical blank port-forward table is not today's live policy.

## Additional archived learning and lab evidence

| Case | Observed or documented | Limit |
|---|---|---|
| IAM lifecycle | Operations-to-Finance transition; disabled identity and final group check | No downstream resource ACL or session revocation test |
| Cisco practice | Connected routes inspected; wrong IOS command mode identified | No completed OSPF adjacency proof |
| Linux monitoring | Disk/process/kernel log inspection and historical resource snapshot | No sustained performance test |
| Archive and restore | Four coursework test files restored | No application restore or hash evidence in original |
| Cyber research/training | Archived completion records and academic analyses | No production incident, legal finding or deployment |
| Static web demos | Reviewed source and local asset paths; forms prevented from posting | Not production security validation |

## Pending work
IPv6 routing and security; same-VLAN microsegmentation; scoped management allowlists; AD-aware backup/restore; independent recovery drill; off-host backup; controlled service updates; monitoring trends, not snapshots. Security add-ons such as Suricata, pfBlockerNG, WireGuard, ntopng and arpwatch were discussed but not documented as installed.

No employer or customer records are included. The original private materials remain with the owner.

## Repository maintenance validation (2026-12-18)

- All 32 project READMEs inspected and indexed; project-specific future acceptance checks added without representing them as completed.
- Repository offline reference, HTML ID/label, targeted credential-pattern and static form-policy checks passed; three guardrail unit tests passed.
- Python/SQLite tests passed against disposable databases, including new rejection cases for unknown identifiers, nonfinite numbers, stale updates, unrelated schemas and SQL-like filter input.
- All 81 tracked raster images reviewed as thumbnails and OCR-processed; five evidence images received additional opaque masks or tighter crops. No test result pixels were reconstructed. Historical versions remain in Git history.
- Browser test launch was unavailable in the local environment; form markup and CSP were checked structurally, not by confirming browser enforcement. Remote workflow status is separate from local validation.

No live networking, directory, Linux service, recovery or security control was retested. External URL reachability and the entire Git history were not scanned. The app uses only Python standard-library modules; Tkinter is optional for the database tests.
