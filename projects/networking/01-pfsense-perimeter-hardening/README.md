# pfSense Perimeter Hardening & Configuration Backup

> Hands-on private lab | Sanitized portfolio edition

## Objective

Establish a conservative edge firewall and protect administrative access and recovery material.

## Implementation

- Reviewed the WAN policy: no user-created inbound pass rules; private/bogon checks remained in place.
- Reviewed NAT port forwarding (empty) and UPnP/PCP (no mapping protocols enabled in the captured settings).
- Selected HTTPS for web administration and retained trusted-LAN access.
- Created an encrypted all-area configuration backup after final policy validation; SSH host keys were selected for backup.

## Verification and observed outcome

This records the November baseline, before a later separate game-service NAT experiment. The empty port-forward list is historical, not a claim about today’s WAN policy.

The WAN log displayed repeated denied unsolicited traffic; this is evidence of filtering, not proof of compromise or a specific attacker. The encrypted backup was reported downloaded; a restoration drill was not performed.

## Evidence

**HTTPS selected for the web configurator.**

![HTTPS selected for the web configurator.](evidence/https-management.png)

**WAN rule table: no user-defined pass rules; private and bogon blocks shown.**

![WAN rule table: no user-defined pass rules; private and bogon blocks shown.](evidence/wan-default-deny.png)

**Port-forward list is empty.**

![Port-forward list is empty.](evidence/no-port-forwards.png)

**Configuration backup options: all areas, encryption selected; password fields removed.**

![Configuration backup options: all areas, encryption selected; password fields removed.](evidence/encrypted-backup.png)

## Scope and limitations

No external port scan, TLS certificate audit, LAN management allowlist, or recovery test was completed. Store backups separately from the password and never commit them.

## Reproducibility and security

Screenshots are selected original captures, cropped or irreversibly masked where necessary. Real network identifiers, credentials, and secret material are omitted. Example configurations, where included, are reconstructed and use documentation-only addresses or placeholders; adapt and test locally rather than importing blindly. No actual firewall backup is distributed.

## References

- [Netgate firewall guidance](https://docs.netgate.com/pfsense/en/latest/firewall/configure.html)
- [Remote GUI administration](https://docs.netgate.com/pfsense/en/latest/recipes/remote-firewall-administration.html)
