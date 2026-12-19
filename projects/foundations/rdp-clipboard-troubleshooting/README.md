[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Systems & virtualization](../../../docs/project-index.md#systems--virtualization)

![Systems & virtualization — 7 documented cases in this track](../../../assets/portfolio/foundations.svg)

# Windows remote administration & clipboard recovery

| Technical focus | Documented outcome / scope |
|---|---|
| SPICE, VirtIO, RDP, NLA | RDP clipboard transfer verified |

> Personal homelab case study · RDP clipboard transfer verified

## Problem
Browser-console clipboard limitations impeded frequent PowerShell administration. SPICE/VirtIO experiments introduced mouse pointer alignment problems.

## Investigation and resolution
- Tested SPICE Guest Tools, VirtIO Serial Driver, display modes and a full VM stop/start.
- Simplified routine Windows administration by selecting Microsoft Remote Desktop.
- Corrected a local/Microsoft account versus server/domain credential-context error, then established the RDP session with the intended account.
- Retained NLA and validated clipboard redirection by pasting text inside the guest.

## Design decision
Use the hypervisor console for boot, recovery and lifecycle management; RDP for routine administration on the private lab network. In more sensitive networks, restrict RDP to approved admin sources, use trusted certificates and controlled remote access, and evaluate disabling clipboard redirection.

No Internet-facing RDP is part of this project. See also [RDP listener recovery](../../networking/09-rdp-service-recovery/README.md).

## Selected evidence

![15 clipboard test success](evidence/15_clipboard_test_success.png)


## Additional evidence (historical, public-safe excerpts)

- [Signed VirtIO serial driver installation prompt.](evidence/virtio-serial-driver.jpg)
- [Hypervisor clipboard configuration.](evidence/vnc-clipboard-option.jpg)
- [Remote Desktop enabled with NLA required.](evidence/rdp-nla.jpg)
- [RDP local clipboard redirection enabled.](evidence/rdp-clipboard.jpg)

## Next acceptance check (proposed)

Test approved RDP access with clipboard enabled and disabled on a disposable guest, validate NLA, and retain console access as the rollback path.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Active Directory · Group Policy security baseline](../active-directory-gpo-hardening/README.md) · [Next: Windows Server network and DNS incident recovery](../windows-dns-incident-recovery/README.md) · [All cases](../../../docs/project-index.md)
