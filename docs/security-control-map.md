# Security control evidence

[Portfolio](../README.md) · [Project index](project-index.md) · [Skills map](skills-map.md) · [Validation register](validation-register.md)


This is a high-level alignment of portfolio work with [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework/faqs) functions, not a compliance assessment. Status applies to the specific historical lab or local test only.

| Function | Evidence or design | Status | Remaining evidence |
|---|---|---|---|
| Govern | [Governance tabletop](../projects/security-research/governance-compliance-tabletop/README.md), [disclosure policy](../SECURITY.md) | Academic design; repository policy documented | Review against actual requirements |
| Identify | [Inventory application](../projects/applications/homelab-command-center/README.md) | Synthetic data and database tests verified | Live authorized asset inventory not connected |
| Protect | [GPO baseline](../projects/foundations/active-directory-gpo-hardening/README.md), [firewall policy](../projects/networking/08-firewall-policy-validation/README.md), [SSH](../projects/networking/02-ssh-authentication-troubleshooting/README.md) | Selected configuration and behavior observed | IPv6, least-privilege egress, management-source restrictions and end-to-end ACLs |
| Detect | [Firewall logging](../projects/networking/08-firewall-policy-validation/README.md), [Linux monitoring](../projects/linux-services/resource-monitoring/README.md) | Point-in-time logs and metrics observed | Alert delivery, retention and sustained measurements |
| Respond | [DNS recovery](../projects/foundations/windows-dns-incident-recovery/README.md), [RDP recovery](../projects/networking/09-rdp-service-recovery/README.md) | Lab service restoration observed | Formal change, communication and repeatability drill |
| Recover | [Archive restore](../projects/linux-services/linux-archive-restore-validation/README.md), [backup automation](../projects/linux-services/backup-recovery-automation/README.md) | Historical file-level recovery observed; service-backup workflow documented | Off-host copy, application restore and measured recovery objectives |

## Secure development

The [repository checks](repository-checks.md), [inventory application](../projects/applications/homelab-command-center/README.md) and [static prototypes](../projects/applications/responsive-web-development/README.md) illustrate selected practices consistent with [NIST SSDF](https://csrc.nist.gov/projects/ssdf): constrained inputs, parameterized values, disposable test data, negative tests, no deployment secrets, and repeatable validation. The application is deliberately local and does not implement authenticated multi-user access. Dependency provenance, Git-history scanning and a complete threat-model review remain outstanding.

[Portfolio](../README.md)
