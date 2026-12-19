[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Systems & virtualization](../../../docs/project-index.md#systems--virtualization)

![Systems & virtualization — 7 documented cases in this track](../../../assets/portfolio/foundations.svg)

# Active Directory · Group Policy security baseline

| Technical focus | Documented outcome / scope |
|---|---|
| Defender Firewall, auditing, SMB signing, workstation GPO | GPO application and client firewall settings verified |

> Personal homelab case study · GPO application and client firewall settings verified

## Objective
Use a dedicated workstation OU and linked GPO to establish a centrally managed Windows security baseline.

| Control | Configured setting |
|---|---|
| Defender Firewall | Enabled for Domain, Private and Public |
| Network defaults | Inbound block / outbound allow |
| Logging | Allowed and dropped traffic; 16,384 KB limit |
| Account hardening | Guest disabled; anonymous SAM/share enumeration blocked |
| SMB | Client and server signing enabled |
| Session control | Inactivity limit of 900 seconds |
| Advanced audit policy | Logons, account lockout, process creation, policy changes, integrity and user management |

## Verification
Built a Windows 11 Pro VM, joined it to the domain and placed it in the target OU. Used `gpupdate`, `gpresult`, `Get-NetFirewallProfile` and `Get-NetConnectionProfile` to verify application and network profile.

```powershell
gpresult /r
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction, LogAllowed, LogBlocked
Get-NetConnectionProfile
```

## Scope
This is an isolated workstation baseline; no claim of full CIS benchmark compliance, endpoint detection coverage or complete audit-event collection. Test GPO changes in a nonproduction OU before wider rollout.

## Selected evidence

![17 gpresult](evidence/17_gpresult.png)

![18 firewall validation](evidence/18_firewall_validation.jpg)


## Additional evidence (historical, public-safe excerpts)

- [Policy linked to workstation OU.](evidence/gpo-scope.jpg)
- [Firewall enabled; default inbound block.](evidence/firewall-profile.jpg)
- [Logging for dropped and successful connections.](evidence/firewall-logging.jpg)
- [Success and failure logon auditing selected.](evidence/audit-logon.jpg)
- [Process creation auditing selected.](evidence/audit-process.jpg)
- [Guest account disabled.](evidence/guest-account.jpg)
- [Anonymous account enumeration restricted.](evidence/anonymous-enumeration.jpg)
- [Client SMB signing configured.](evidence/smb-client-signing.jpg)
- [Server SMB signing configured.](evidence/smb-server-signing.jpg)
- [900-second inactivity limit.](evidence/idle-lock.jpg)
- [Computer policy update succeeded.](evidence/policy-refresh.jpg)
- [Domain-authenticated network profile.](evidence/domain-profile.jpg)

## Next acceptance check (proposed)

Check resultant policy on a test workstation, generate one benign audited event, and test SMB signing against an authorized share. Retain a test OU and unlink the new GPO if login or access is affected.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Windows Server 2025 · Active Directory & DNS](../windows-server-ad-dns/README.md) · [Next: Windows remote administration & clipboard recovery](../rdp-clipboard-troubleshooting/README.md) · [All cases](../../../docs/project-index.md)
