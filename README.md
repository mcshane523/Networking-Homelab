![Michael McShane — networking, systems administration and cybersecurity](assets/portfolio/hero.svg)

# Networking Homelab

**32 documented cases · Network & systems administration · Cybersecurity**

Hands-on infrastructure projects from an independently operated homelab: networking, virtualization, Linux and Windows Server administration, security controls, incident recovery, and software tooling. Includes real lab work, a desktop application, simulator exercises and clearly labeled academic designs.

[Project index](docs/project-index.md) · [Skills & evidence](docs/skills-map.md) · [Validation register](docs/validation-register.md) · [LinkedIn](https://www.linkedin.com/in/michael-mcshane-35362a1b3/)

## Start here

| Showcase | Demonstrates | Verified or documented outcome |
|---|---|---|
| [Enterprise network capstone](projects/networking/10-enterprise-homelab-capstone/README.md) | pfSense, 802.1Q, Proxmox, AD DNS, routed firewall policy | Staged guest migration, IPv4 reachability and domain trust; management access blocked |
| [Firewall policy validation](projects/networking/08-firewall-policy-validation/README.md) | Stateful segmentation, positive/negative tests, logging | 17 matched deny events (including retries); logged management TCP blocks |
| [Active Directory security baseline](projects/foundations/active-directory-gpo-hardening/README.md) | Group Policy, endpoint firewall, account and SMB hardening | GPO application and client firewall profiles verified |
| [Linux service operations](projects/linux-services/systemd-service-automation/README.md) | systemd, service recovery, scheduled maintenance | Enabled and active service documented; scheduled execution not independently evidenced |
| [HomeLab Command Center](projects/applications/homelab-command-center/README.md) | Python, SQLite, relational design and tests | Reproducible local inventory app with automated integrity and CRUD tests |

## Portfolio tracks

![Portfolio coverage: 11 Networks & segmentation, 7 Systems & virtualization, 7 Linux & service operations, 2 Infrastructure tooling, 5 Defensive security research](assets/portfolio/coverage.svg)

| Track | Explore |
|---|---|
| [Networks & segmentation (11)](docs/project-index.md#networks--segmentation) | pfSense, VLANs, NAT, firewall policy and network recovery |
| [Systems & virtualization (7)](docs/project-index.md#systems--virtualization) | Hypervisors, Active Directory, Group Policy and Windows recovery |
| [Linux & service operations (7)](docs/project-index.md#linux--service-operations) | Linux services, performance, connectivity and file-level recovery |
| [Infrastructure tooling (2)](docs/project-index.md#infrastructure-tooling) | Reproducible local application and static web prototypes |
| [Defensive security research (5)](docs/project-index.md#defensive-security-research) | Academic designs, defensive methodology and guided training |

## Architecture

```mermaid
flowchart TD
  WAN[Internet] --> FW[pfSense edge]
  FW -->|Native management + tagged server network| SW[Managed switch]
  SW --> AP[Wireless AP]
  SW --> WS[Trusted admin workstation]
  SW --> H1[Proxmox node A]
  SW --> H2[Proxmox node B]
  H1 --> L[Linux VM]
  H1 --> DC[Windows Server AD DS + DNS]
  H2 --> C[Windows domain client]
  C -. AD DNS and trust .-> DC
```

Historical logical view; sanitized addresses and identifiers. See [architecture and trust boundaries](projects/networking/10-enterprise-homelab-capstone/architecture.md) and [acceptance tests](projects/networking/10-enterprise-homelab-capstone/acceptance-tests.md).

## Operations, evidence & quality

| Reference | Purpose |
|---|---|
| [Skills and evidence map](docs/skills-map.md) | Map technical competencies to evidence |
| [Validation and evidence register](docs/validation-register.md) | What was and was not demonstrated |
| [Infrastructure incident triage](docs/infrastructure-incident-triage.md) | Read-only diagnostic guide |
| [Security control evidence](docs/security-control-map.md) | High-level NIST CSF alignment and remaining validation |
| [Repository checks](docs/repository-checks.md) | Reproducible local checks and CI instructions |
| [Security and disclosure](SECURITY.md) | Public repository safety and reporting |

## Scope and integrity

Implemented lab changes, point-in-time observations, simulator tasks, academic designs and proposed improvements are distinguished throughout. Evidence is historical; reconstructed examples are not exported settings. The network is not represented as production, highly available or certified compliant. Do not apply example configurations to a live environment without approval, review and a recovery path. No employer or customer infrastructure is represented.
