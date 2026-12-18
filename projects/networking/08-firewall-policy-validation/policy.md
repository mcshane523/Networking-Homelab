# IPv4 server interface policy

| Order | Action | Protocol | Source | Destination | Port/type | Log |
|---|---|---|---|---|---|---|
| 1 | Pass | ICMP | Server subnet | Server gateway | Echo request | No |
| 2 | Pass | TCP/UDP | Server subnet | Firewall self | 53 | No |
| 3 | Block | Any | Server subnet | Firewall self | Any | Yes |
| 4 | Block | Any | Server subnet | RFC1918 alias | Any | Yes |
| 5 | Pass | Any | Server subnet | Any remaining | Any | No |

RFC1918 alias: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`. These are standards-defined ranges, not actual lab addresses. First-match processing on ingress; stateful return traffic differs from newly initiated traffic. Rule 5 permits broad remaining IPv4 egress, not least-privilege outbound access. IPv6 requires separate review.

| Validation | Observed |
|---|---|
| Gateway echo | Success |
| External IPv4 echo | 4/4 |
| DNS | Answer returned |
| Domain secure channel | True |
| TCP 443 to firewall | False; deny logged |
| TCP 8006 to hypervisor | False; deny logged |

Use fresh sessions for rule validation; avoid resetting the entire firewall state table on a live network.
