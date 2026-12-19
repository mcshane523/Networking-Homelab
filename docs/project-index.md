# Project index · 32 documented cases

[Portfolio](../README.md) · [Skills and evidence](skills-map.md) · [Validation register](validation-register.md)

![Portfolio coverage: 11 Networks & segmentation, 7 Systems & virtualization, 7 Linux & service operations, 2 Infrastructure tooling, 5 Defensive security research](../assets/portfolio/coverage.svg)

**Navigate by track:** [Networks & segmentation (11)](#networks--segmentation) · [Systems & virtualization (7)](#systems--virtualization) · [Linux & service operations (7)](#linux--service-operations) · [Infrastructure tooling (2)](#infrastructure-tooling) · [Defensive security research (5)](#defensive-security-research)

The cases include independent lab work, historical observations, coursework, simulations and proposed designs. Each entry preserves the documented result or scope; related networking cases describe phases of a shared implementation.

## Networks & segmentation

![Networks & segmentation](../assets/portfolio/networking.svg)

pfSense, VLANs, NAT, firewall policy and network recovery.

| Project | Focus | Observed result / scope |
|---|---|---|
| [pfSense perimeter hardening](../projects/networking/01-pfsense-perimeter-hardening/README.md) | WAN policy, HTTPS and encrypted config backup | Validated controls; restore untested |
| [SSH public-key authentication](../projects/networking/02-ssh-authentication-troubleshooting/README.md) | Ed25519, SSHGuard and diagnostic runbook | Successful authenticated session |
| [802.1Q VLAN segmentation](../projects/networking/03-8021q-vlan-segmentation/README.md) | Tagged switch ports, native management, routed server VLAN | Guest gateway and external connectivity verified |
| [Proxmox virtual networking](../projects/networking/04-proxmox-virtual-networking/README.md) | VLAN-aware Linux bridges and tagged vNICs | Both nodes configured and guest paths tested |
| [Ubuntu network migration](../projects/networking/05-ubuntu-network-migration/README.md) | Static IPv4, route and DNS troubleshooting, Netplan | IPv4 4/4 replies after cutover |
| [Active Directory DNS migration](../projects/networking/06-active-directory-dns-migration/README.md) | Staged readdressing, AD-integrated DNS and health checks | DNS registration and dcdiag observed |
| [Windows client VLAN integration](../projects/networking/07-windows-client-vlan-migration/README.md) | Domain trust, static networking and endpoint testing | Secure channel True; IPv4 4/4 |
| [Stateful firewall validation](../projects/networking/08-firewall-policy-validation/README.md) | Ordered IPv4 rules and monitored deny events | 17 matched deny events; HTTPS management blocked |
| [RDP listener recovery](../projects/networking/09-rdp-service-recovery/README.md) | Windows service and TCP listener troubleshooting | Listener and TCP reachability restored |
| [Enterprise network capstone](../projects/networking/10-enterprise-homelab-capstone/README.md) | Cross-platform integration and acceptance testing | IPv4 boundary validated; IPv6 not verified |
| [Cisco IOS routing and switching practice](../projects/networking/cisco-routing-switching-practice/README.md) | Connected routes, OSPF mode and verification | CLI troubleshooting; full convergence unverified |

## Systems & virtualization

![Systems & virtualization](../assets/portfolio/foundations.svg)

Hypervisors, Active Directory, Group Policy and Windows recovery.

| Project | Focus | Observed result / scope |
|---|---|---|
| [Infrastructure build & Proxmox cluster](../projects/foundations/pfsense-proxmox-cluster/README.md) | pfSense, DHCP/NAT, managed switching, Corosync | Two-node quorum and IPv4 connectivity verified |
| [Ubuntu Server deployment on Proxmox](../projects/foundations/ubuntu-proxmox-deployment/README.md) | KVM/QEMU, Ubuntu, SSH, QEMU Guest Agent | Guest installed and agent integration validated |
| [Windows Server 2025 · Active Directory & DNS](../projects/foundations/windows-server-ad-dns/README.md) | AD DS, DNS, OU/RBAC design, GPO, PowerShell | Domain promotion and directory diagnostics validated |
| [Active Directory · Group Policy security baseline](../projects/foundations/active-directory-gpo-hardening/README.md) | Defender Firewall, auditing, SMB signing, workstation GPO | GPO application and client firewall settings verified |
| [Windows remote administration & clipboard recovery](../projects/foundations/rdp-clipboard-troubleshooting/README.md) | SPICE, VirtIO, RDP, NLA | RDP clipboard transfer verified |
| [Windows Server network and DNS incident recovery](../projects/foundations/windows-dns-incident-recovery/README.md) | IPv4 routing, AD DNS, stale forwarders, IPv6 diagnosis | IPv4 internet and DNS restored |
| [Active Directory identity lifecycle](../projects/foundations/active-directory-identity-lifecycle/README.md) | Joiner/mover/leaver, role groups and deprovisioning | Disabled test identity; role revoked |

## Linux & service operations

![Linux & service operations](../assets/portfolio/linux-services.svg)

Linux services, performance, connectivity and file-level recovery.

| Project | Focus | Observed result / scope |
|---|---|---|
| [Virtualized Linux dedicated server](../projects/linux-services/virtualized-game-server/README.md) | Proxmox, Ubuntu Server, SteamCMD, workload migration | Startup and migrated world load observed |
| [Linux service management & automation](../projects/linux-services/systemd-service-automation/README.md) | systemd units, Bash administration and timers | Service active; maintenance timers reported registered |
| [Remote workload connectivity & NAT](../projects/linux-services/remote-service-networking/README.md) | pfSense IPv4 NAT, UDP sockets, end-to-end testing | Remote connection reported successful |
| [Backup & recovery automation](../projects/linux-services/backup-recovery-automation/README.md) | Bash, tar, systemd timers, retention and integrity checks | Automation documented; restore not tested |
| [Linux resource monitoring & latency investigation](../projects/linux-services/resource-monitoring/README.md) | top, free, CPU/memory triage | Point-in-time baseline captured |
| [Linux performance and log analysis](../projects/linux-services/linux-performance-log-analysis/README.md) | Resource monitoring and OS logs | Point-in-time monitoring captured |
| [Linux archive and restore](../projects/linux-services/linux-archive-restore-validation/README.md) | Tar archives and file-level recovery | Four test files restored |

## Infrastructure tooling

![Infrastructure tooling](../assets/portfolio/applications.svg)

Reproducible local application and static web prototypes.

| Project | Focus | Observed result / scope |
|---|---|---|
| [HomeLab Command Center](../projects/applications/homelab-command-center/README.md) | Python, Tkinter, SQLite, relational design & automated tests | Working desktop application; database tests included |
| [Responsive web development](../projects/applications/responsive-web-development/README.md) | Three responsive HTML/CSS prototypes | Local static demos; no backend |

## Defensive security research

![Defensive security research](../assets/portfolio/security-research.svg)

Academic designs, defensive methodology and guided training.

| Project | Focus | Observed result / scope |
|---|---|---|
| [Server hardening and monitoring plan](../projects/security-research/server-hardening-monitoring-plan/README.md) | Baselines, least privilege, logging, recovery | Academic design; deployment not claimed |
| [Digital forensics and incident response](../projects/security-research/digital-forensics-incident-response/README.md) | Evidence handling, legal and ethical considerations | Guided learning rooms completed |
| [Cyber governance and compliance tabletop](../projects/security-research/governance-compliance-tabletop/README.md) | Access revocation and breach escalation | Fictional academic scenarios |
| [Software supply-chain security](../projects/security-research/software-supply-chain-risk/README.md) | Third-party trust and defensive controls | Historical research case study |
| [Passive reconnaissance methodology](../projects/security-research/passive-reconnaissance-methodology/README.md) | DNS and registration records | Academic practice; target details excluded |

## Operations reference

[Infrastructure incident triage playbook](infrastructure-incident-triage.md) — generic operational guidance using independent lab examples, not an employer/customer case study.

[Return to portfolio](../README.md)
