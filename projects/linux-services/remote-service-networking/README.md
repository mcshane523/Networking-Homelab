[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Remote workload connectivity & NAT

| Technical focus | Documented outcome / scope |
|---|---|
| pfSense IPv4 NAT, UDP sockets, end-to-end testing | Remote connection reported successful |

> Personal homelab case study · Remote connection reported successful

## Objective
Establish narrowly scoped external access to an authorized dedicated workload without exposing SSH, RDP or hypervisor administration.

## Investigation
- Diagnosed connectivity at the NIC, routing and NAT layers; compared the edge WAN lease with the external address.
- Confirmed the application was listening on the expected UDP sockets.
- Corrected the edge configuration and associated filter rule for the application-specific UDP range.
- Kept password authentication and disabled public server listing; a remote direct-connect test succeeded according to the operator.

## Security boundary
Historical incident: the November edge baseline had no port forwards. This December workload subsequently introduced a specific UDP forwarding experiment. The actual address, rule values tied to the active endpoint and credentials are not published. Private listing is not authentication; restrict remote sources where practical and keep management interfaces private. A password-protected public UDP listener is not equivalent to VPN-only access.

No external scanner or continuous availability measurement is claimed.

## Selected evidence

![04 valheim udp sockets listening](evidence/04_valheim_udp_sockets_listening.png)


## Additional evidence (historical, public-safe excerpts)

- [Historical local connectivity test with zero lost packets.](evidence/ping-validation.jpg)

## Next acceptance check (proposed)

Validate the permitted workload from an authorized external client, verify management remains inaccessible through the edge, and document removal of the temporary forwarding rule if no longer needed.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Linux service management & automation](../systemd-service-automation/README.md) · [Next: Backup & recovery automation](../backup-recovery-automation/README.md) · [All cases](../../../docs/project-index.md)
