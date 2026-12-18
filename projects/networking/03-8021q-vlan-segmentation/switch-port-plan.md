# Sanitized switch port plan

| Logical port | Native VLAN | Tagged server VLAN |
|---|---|---|
| Router uplink | Untagged | Tagged |
| Hypervisor A | Untagged | Tagged |
| Hypervisor B | Untagged | Tagged |
| Other LAN ports | Untagged | Not member |

Keep the native VLAN/PVID consistent at both ends. Assign the tagged VLAN on the firewall LAN-facing interface and on the virtualization guest NIC. The sample topology is illustrative; no live addresses or hardware identifiers are included.
