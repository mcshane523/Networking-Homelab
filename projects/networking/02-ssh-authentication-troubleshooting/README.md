# SSH Public-Key Authentication & Troubleshooting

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

Screenshots are selected original captures, cropped or irreversibly masked where necessary. Real network identifiers, credentials, and secret material are omitted. Example configurations, where included, are reconstructed and use documentation-only addresses or placeholders; adapt and test locally rather than importing blindly. No actual firewall backup is distributed.

## References

- [Netgate documentation](https://docs.netgate.com/pfsense/en/latest/)
- [OpenSSH manual](https://man.openbsd.org/ssh)
