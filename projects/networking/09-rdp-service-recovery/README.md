[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Remote Desktop Listener & Connectivity Recovery

| Technical focus | Documented outcome / scope |
|---|---|
| Windows service and TCP listener troubleshooting | Listener and TCP reachability restored |

> Hands-on private lab | Sanitized portfolio edition

## Objective

Restore authorized local remote administration by troubleshooting service state, listener configuration and TCP reachability.

## Implementation

- Confirmed Windows 11 Pro, Remote Desktop enabled, TermService running, but no rdp-tcp listener and no usable TCP 3389 connection.
- Inspected listener registry settings and checked the policy override without editing registry values.
- Started the stopped user-mode port redirector service; this alone did not restore the listener.
- Restarted only the Windows client VM and confirmed rdp-tcp in Listen state.
- Re-tested TCP 3389 from the management workstation; it changed from False to True. Subsequent RDP access was confirmed using the VM account.

## Verification and observed outcome

A restart correlated with recovery. The underlying cause of the missing listener was not conclusively identified. No password reset, firewall shutdown or WAN port forwarding was required.

## Evidence

**Initial session list had no rdp-tcp listener; account masked.**

![Initial session list had no rdp-tcp listener; account masked.](evidence/before-listener.png)

**After VM restart, rdp-tcp reports Listen; account and unique listener identifier masked.**

![After VM restart, rdp-tcp reports Listen; account and unique listener identifier masked.](evidence/after-restart-listener.png)

**RDP TCP reachability changed from False to True; endpoint addresses removed.**

![RDP TCP reachability changed from False to True; endpoint addresses removed.](evidence/tcp-access-recovered.png)

## Scope and limitations

Do not disable NLA or open RDP to the internet. No root-cause assertion beyond observed service/listener behavior.

## Reproducibility and security

Historical evidence and reconstructed examples follow the [security and disclosure policy](../../../SECURITY.md). Adapt examples in an authorized test environment; no live configuration backup is distributed.

## References

- [Microsoft RDP troubleshooting](https://learn.microsoft.com/en-us/troubleshoot/windows-server/remote/remote-desktop-cannot-connect-remote-computer)

## Next acceptance check (proposed)

Capture listener and service state with the [read-only diagnostics](diagnostic-commands.ps1) before another intervention; test an approved source and denied source. Preserve NLA and console recovery.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Stateful firewall validation](../08-firewall-policy-validation/README.md) · [Next: Enterprise network capstone](../10-enterprise-homelab-capstone/README.md) · [All cases](../../../docs/project-index.md)
