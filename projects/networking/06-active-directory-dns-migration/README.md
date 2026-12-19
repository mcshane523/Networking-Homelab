[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Active Directory Domain Controller & DNS Migration

| Technical focus | Documented outcome / scope |
|---|---|
| Staged readdressing, AD-integrated DNS and health checks | DNS registration and dcdiag observed |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Readdress a Windows Server domain controller onto the server VLAN while preserving AD DNS and directory health.

## Implementation

- Captured pre-change dcdiag and verbose DNS test results.
- Staged a static address on the tagged second NIC with DNS registration disabled during staging.
- Verified source-specific gateway reachability and DNS response on the new address before cutover.
- Set the new default route and self-hosted AD DNS, enabled DNS registration on the new NIC, disabled the legacy NIC, and refreshed DNS registration.
- Confirmed the domain and controller A records resolved to the new IPv4 address; dcdiag /q produced no errors.
- Reconnected to the new address via RDP using the correct domain administrator account.

## Verification and observed outcome

DNS re-registration returned NERR_Success. The new route and A records were visible. The Windows client later returned True for its domain secure channel.

## Evidence

**Pre-change dcdiag /q returned no reported errors.**

![Pre-change dcdiag /q returned no reported errors.](evidence/prechange-dcdiag.png)

**Directory DNS re-registration returned NERR_Success; account prompt removed.**

![Directory DNS re-registration returned NERR_Success; account prompt removed.](evidence/dns-registration.png)

**Post-change dcdiag /q returned no reported errors.**

![Post-change dcdiag /q returned no reported errors.](evidence/postchange-dcdiag.png)

## Scope and limitations

A current AD-aware system-state backup was recommended but not evidenced. No full post-change DNS diagnostic, reboot, stale IPv6 record audit or replication/failover test is claimed. Do not use the example as a blind production migration script.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Microsoft DNS client settings](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/best-practices-for-dns-client-settings)
- [Multihomed DC DNS behavior](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/active-directory-communication-fails)
- [DCDiag](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dcdiag)

## Next acceptance check (proposed)

Confirm an AD-aware system-state backup and recovery access, then run a full DNS diagnostic and inspect stale A/AAAA records; retain a documented rollback until client authentication and DNS are verified. See the [migration runbook](migration-runbook.md).

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Ubuntu network migration](../05-ubuntu-network-migration/README.md) · [Next: Windows client VLAN integration](../07-windows-client-vlan-migration/README.md) · [All cases](../../../docs/project-index.md)
