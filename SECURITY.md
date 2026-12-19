# Security and public disclosure

[Portfolio](README.md) · [Project index](docs/project-index.md) · [Repository checks](docs/repository-checks.md)

This repository is public. It contains personal lab case studies, sanitized evidence and reconstructed reference configurations. Do not commit live credentials, SSH private keys, firewall configuration exports, private screenshots, live addressing, packet captures, employer/customer data, or populated database binaries. Historical Git objects may retain previously published content; a working-tree redaction does not remove earlier versions.

Use RFC 5737 TEST-NET values or clearly marked placeholders for examples. Never apply an example blindly to a live network. Before publishing a screenshot, crop or irreversibly mask IPs, identifiers, keys, addresses, account names and extraneous desktop content; strip metadata and re-review the final pixels. Validate assertions against the source evidence.

Use GitHub private vulnerability reporting if enabled or contact the repository owner privately. Report an accidentally disclosed secret privately, do not paste it into a public issue, and rotate or revoke the credential before treating removal as sufficient. Do not submit sensitive logs to public issues.

The network projects describe a point-in-time personal lab, not hardened production deployment, audited compliance, guaranteed protection or live status.

## Verification boundaries

Use the [repository checks](docs/repository-checks.md) before proposing changes. The automated pattern checks complement—not replace—GitHub secret scanning and push protection, independent scans, and human review of the complete diff and evidence pixels. Review changes on a branch; never bypass branch protections or add credentials to workflows. Where examples are only planned or were not exercised, label them accordingly.
