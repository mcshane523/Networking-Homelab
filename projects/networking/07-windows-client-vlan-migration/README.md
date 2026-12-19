[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Windows 11 Domain Client VLAN Integration

| Technical focus | Documented outcome / scope |
|---|---|
| Domain trust, static networking and endpoint testing | Secure channel True; IPv4 4/4 |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Move a domain-joined client on the second hypervisor into the server VLAN and retain domain trust.

## Implementation

- Verified the original client address, DNS and additional unconfigured NIC.
- Assigned a static IPv4 address on the tagged NIC and confirmed Preferred state and gateway reachability.
- Pointed the client at the migrated AD DNS server and configured the VLAN default route.
- Disabled the old NIC, reconnected by RDP at the new address, and tested internet, DNS and domain secure channel.
- Re-ran the connectivity checks after the firewall policy was applied.

## Verification and observed outcome

Test-ComputerSecureChannel returned True; public DNS names resolved and IPv4 internet ping returned 4/4 replies, 0% loss. Remote Desktop reconnected using the new address.

## Evidence

**New client IPv4 address reached Preferred state; address masked.**

![New client IPv4 address reached Preferred state; address masked.](evidence/static-address-state.png)

**Secure-channel test True; four internet ping replies and zero loss; DNS answer addresses removed.**

![Secure-channel test True; four internet ping replies and zero loss; DNS answer addresses removed.](evidence/domain-trust-and-ping.png)

## Scope and limitations

A fresh uncached DNS lookup after the final cache flush, explicit GPO refresh, interactive domain logon, and reboot persistence can be verified in a future maintenance window. No claim of new domain join or GPO migration.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Microsoft secure channel](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/test-computersecurechannel)
- [DNS client recommendations](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/best-practices-for-dns-client-settings)

## Next acceptance check (proposed)

Run the [read-only verification script](validate-client.ps1) following a reboot; verify DNS and the secure channel, then test a fresh management connection from an approved source. Restore the former NIC configuration if needed.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Active Directory DNS migration](../06-active-directory-dns-migration/README.md) · [Next: Stateful firewall validation](../08-firewall-policy-validation/README.md) · [All cases](../../../docs/project-index.md)
