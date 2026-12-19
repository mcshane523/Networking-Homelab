# Windows Server 2025 · Active Directory & DNS

> Personal homelab case study · Domain promotion and directory diagnostics validated

## Objective
Build a controlled Microsoft directory-services environment with a single domain controller in a Proxmox VM.

## Implementation
- Installed Windows Server 2025 and configured stable private addressing before promotion.
- Installed AD DS and DNS, then promoted the server as the first controller of an isolated lab forest.
- Created separate OUs for users, computers, servers and security groups; created illustrative role-based groups and enabled test accounts.
- Linked a user policy to limit access to Control Panel and PC settings.
- Used Wireshark to inspect TCP/DNS/ICMP traffic; no raw packet capture is published.

## Validation
```powershell
Get-ADDomain
Get-ADGroup -Filter * | Select-Object Name,GroupScope,GroupCategory
Get-DnsServerZone
dcdiag
```

The role installation and promotion completed; AD-integrated DNS zones and displayed directory partition checks were verified. Later readdressing is described in [AD DNS migration](../../networking/06-active-directory-dns-migration/README.md).

## Scope
This is single-controller lab validation, not a multi-site AD replication, production RBAC audit or disaster recovery test.

## Selected evidence

![14 dns zones](evidence/14_dns_zones.jpg)

![15 dcdiag passed](evidence/15_dcdiag_passed.jpg)

[Return to portfolio](../../../README.md)


## Additional evidence (historical, public-safe excerpts)

- [PowerShell group classification output; generic lab groups.](evidence/group-verification.jpg)
