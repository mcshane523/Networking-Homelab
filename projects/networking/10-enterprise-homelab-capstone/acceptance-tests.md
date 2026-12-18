# Integration acceptance tests

| Control / service | Observed result | Scope |
|---|---|---|
| Linux gateway / internet ICMP | Pass, no packet loss in sample | IPv4 |
| Linux DNS | Resolved via new interface | DNS lookup only |
| Linux SSH from management | Connected | Before cutover; session retained afterward |
| DC DNS records | Updated to new IPv4 address | A records |
| DC diagnostics | `dcdiag /q` returned to prompt without errors | Limited diagnostic |
| Windows client RDP | Reconnected at new address | Management-originated flow |
| Windows secure channel | True | Existing domain trust |
| Gateway / internet ICMP | Pass | Windows client after firewall rule changes |
| Firewall GUI from server VLAN | Blocked and logged | TCP 443 |
| Hypervisor GUI from server VLAN | Blocked and logged | TCP 8006 |
| Firewall logging | 17 matched deny entries | Filtered view, includes retransmissions |
| Encrypted firewall backup | Download reported | Restore not tested |

Not completed: IPv6 security validation, same-segment isolation, AD-aware backup confirmation, full post-change DNS diagnostics, and security package installation.
