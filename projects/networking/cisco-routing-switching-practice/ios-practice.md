# IOS practice checklist

These are independent simulated network examples, not proprietary course solutions. Run commands one at a time in an authorized lab.

| Command | Purpose |
|---|---|
| `enable` | Enter privileged EXEC. |
| `show ip interface brief` | Check interface addressing and line/protocol status. |
| `show ip route connected` | Confirm directly associated networks. |
| `configure terminal` | Enter global configuration. |
| `router ospf 1` | Enter a local OSPF process. |
| `network 203.0.113.0 0.0.0.3 area 0` | Match the example transit interface to Area 0. |
| `end` | Return to privileged EXEC. |
| `show ip ospf neighbor` | Inspect neighbor state; Full is the intended result on a point-to-point link. |
| `show ip route ospf` | Look for learned prefixes. |
| `show vlan brief` | Inspect VLAN membership on supported switches. |
| `show interfaces trunk` | Inspect trunk roles and permitted VLANs. |
| `show spanning-tree` | Inspect root, port roles and state; distinguish RSTP from legacy STP. |

Verify end-to-end ICMP with known simulator hosts, and record route and neighbor output. Do not infer convergence solely from successful configuration syntax.
