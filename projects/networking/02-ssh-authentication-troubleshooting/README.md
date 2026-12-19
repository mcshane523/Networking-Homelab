[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# SSH Public-Key Authentication & Troubleshooting

| Technical focus | Documented outcome / scope |
|---|---|
| Ed25519, SSHGuard and diagnostic runbook | Successful authenticated session |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Secure firewall console access and diagnose authentication failures using observed client and server behavior.

## Implementation

- Configured a passphrase-protected Ed25519 identity and authorized its public key in the firewall account configuration.
- Selected public-key-only SSH authentication.
- Used verbose SSH output and local key derivation to distinguish the server accepting a public key from successful proof of possession.
- Inspected SSHGuard logs and its active table after repeated failures; avoided changing firewall protections unnecessarily.
- Retried authentication successfully and reached the pfSense console.

## Verification and observed outcome

The SSHGuard logs showed escalating temporary blocks; the table was empty at inspection. The final console login worked. An incorrectly entered or pasted passphrase was suspected, not independently proven.

## Evidence

**SSH server enabled with public-key-only authentication.**

![SSH server enabled with public-key-only authentication.](evidence/public-key-only.png)

**SSHGuard table empty at the time of the check.**

![SSHGuard table empty at the time of the check.](evidence/sshguard-table.png)

**Successful firewall SSH session reached its console menu; device ID, addresses and key information omitted.**

![Successful firewall SSH session reached its console menu; device ID, addresses and key information omitted.](evidence/authenticated-console.png)

## Scope and limitations

No brute-force simulation, internet-exposed SSH, or secret material is included. Host fingerprints, authorized key contents and original paths are withheld.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Netgate documentation](https://docs.netgate.com/pfsense/en/latest/)
- [OpenSSH manual](https://man.openbsd.org/ssh)

## Next acceptance check (proposed)

From an authorized management client, confirm a correct key works and an unauthorized key is rejected without changing SSHGuard or opening WAN SSH. Verify the host fingerprint out of band. See the [diagnostic runbook](diagnostic-runbook.md).

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: pfSense perimeter hardening](../01-pfsense-perimeter-hardening/README.md) · [Next: 802.1Q VLAN segmentation](../03-8021q-vlan-segmentation/README.md) · [All cases](../../../docs/project-index.md)
