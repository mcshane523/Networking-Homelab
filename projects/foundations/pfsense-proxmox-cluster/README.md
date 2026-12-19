# Infrastructure build & Proxmox cluster

> Personal homelab case study · Two-node quorum and IPv4 connectivity verified

## Objective
Build an owned environment for network and systems administration with a dedicated edge firewall, managed switching, a downstream wireless AP, and two physical hypervisors.

## Implementation
- Deployed pfSense on dedicated fanless hardware, with DHCP, NAT and routing as the main edge services.
- Installed Proxmox VE on two mini PCs and configured static management networking.
- Diagnosed failed cluster join following a subnet change: stale host mappings, old Corosync ring address, and certificate identity.
- Corrected the host mappings and cluster network identity, regenerated certificates, then joined the second node.
- Removed competing DHCP by converting the consumer router into an AP. Recovered WAN IPv4 after correcting the modem handoff.

## Results
- Both nodes communicated and the cluster reported quorum with two votes.
- Wireless clients received addressing from pfSense; direct IPv4 and external DNS tests passed.
- Later VLAN work is documented in the [network capstone](../../networking/10-enterprise-homelab-capstone/README.md).

Two nodes on local storage are not evidence of high availability. Shared storage, quorum resilience, failover, and restoration drills are follow-up work, not achieved claims.

## References
[Proxmox administration guide](https://pve.proxmox.com/pve-docs/) · [Netgate documentation](https://docs.netgate.com/pfsense/en/latest/)

## Selected evidence

![15 cluster quorum status](evidence/15_cluster_quorum_status.png)

![25 dns resolution validation](evidence/25_dns_resolution_validation.jpg)

[Return to portfolio](../../../README.md)


## Additional evidence (historical, public-safe excerpts)

- [Managed switch link speeds and packet counters.](evidence/switch-link-statistics.jpg)
- [Historical peer ping: all four packets returned; address already masked.](evidence/cluster-peer-connectivity.jpg)
- [WAN DHCP status, addressing masked.](evidence/wan-dhcp-status.jpg)
