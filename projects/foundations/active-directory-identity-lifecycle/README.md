[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Systems & virtualization](../../../docs/project-index.md#systems--virtualization)

![Systems & virtualization — 7 documented cases in this track](../../../assets/portfolio/foundations.svg)

# Active Directory identity lifecycle | Joiner, mover, leaver

| Technical focus | Documented outcome / scope |
|---|---|
| Joiner/mover/leaver, role groups and deprovisioning | Disabled test identity; role revoked |

**Hands-on lab · evidence retained · isolated directory**

## Objective
Demonstrate role-based group membership throughout an employee lifecycle, using a fictional test identity. Keep administrative accounts, standard users, groups and disabled identities in dedicated OUs.

## Implementation and observations
| Stage | Administrative change | Verification |
|---|---|---|
| Directory structure | Created IAM-Lab with Users, Groups, Admin Accounts and Disabled Users | OU tree visible |
| Joiner | Created fictional Marcus Reed and assigned Operations | Standard domain group plus Operations |
| Mover | Removed Operations, assigned Finance and changed department | Finance membership and department observed |
| Leaver | Removed Finance, disabled account and moved it to Disabled Users | Enabled=False; only Domain Users remains |

Groups for IT, Operations, Finance and Server Admins were created as global security groups. The administrative OU separates object management, not a demonstration of privileged account enforcement.

## Repeatable verification
In a disposable test domain, select a known test user with `Get-ADUser`. Review membership with `Get-ADPrincipalGroupMembership`. Revalidate enabled status and membership after each authorized change. Use a change record and explicit identification rather than a broad filter in production.

## Outcome and limits
The original ADUC and PowerShell records show the complete joiner/mover/leaver sequence. This validates directory object state, not file-share ACL enforcement, token revocation latency, automatic account provisioning or real employee records. The domain namespace is excluded from the public images.


## Additional evidence (historical, public-safe excerpts)

- [Dedicated OU hierarchy.](evidence/ou-design.jpg)
- [Global security groups; domain navigation omitted.](evidence/security-groups.jpg)
- [PowerShell checks of Operations-to-Finance transition.](evidence/role-transition.jpg)
- [Finance department shown in ADUC.](evidence/department-change.jpg)
- [Disabled test account and final Domain Users membership; namespace masked.](evidence/deprovisioned-user.jpg)

## Next acceptance check (proposed)

In an isolated domain, grant a fictional role access to a test share; test that role change and leaver disablement deny the intended new sessions. Assess session/token lifetime separately.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Windows Server network and DNS incident recovery](../windows-dns-incident-recovery/README.md) · [All cases](../../../docs/project-index.md)
