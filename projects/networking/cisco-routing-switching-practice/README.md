[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Networks & segmentation](../../../docs/project-index.md#networks--segmentation)

![Networks & segmentation — 11 documented cases in this track](../../../assets/portfolio/networking.svg)

# Cisco IOS routing and switching practice

| Technical focus | Documented outcome / scope |
|---|---|
| Connected routes, OSPF mode and verification | CLI troubleshooting; full convergence unverified |

**Simulator practice · recorded CLI troubleshooting · illustrative reference**

## Scenario
Practice IPv4 routing between two routers and attached networks while learning CCNA-level IOS modes, connected routes, OSPF configuration and Layer 2 fundamentals.

The session records show a connected-route inspection on a simulated router. An OSPF `network … area 0` statement failed at the privileged EXEC prompt, which is not the configuration context for this command. The troubleshooting lesson was to enter global configuration and the OSPF router process before issuing network statements.

## Reproduction plan
Use an isolated simulator with fictional documentation networks:
```mermaid
flowchart LR
  A[LAN A 192.0.2.0/24] --- RA[Router A]
  RA ---|203.0.113.0/30| RB[Router B]
  RB --- B[LAN B 198.51.100.0/24]
```
Configure interface addresses appropriate to the simulator. Verify interface status and connected routes first, then configure the selected OSPF process using matching area and subnet wildcard masks. Consult [IOS command reference](ios-practice.md) for the original learning-oriented checklist.

## Scope
Connected route inspection and the incorrect CLI mode were observed. The example addresses and commands are a fresh reference, not exported configuration. A successful OSPF adjacency, learned route, STP root election, convergence timing, and cross-LAN ping are not claimed as verified.

## Next acceptance check (proposed)

In the isolated simulator, capture OSPF neighbor state, learned routes and a successful cross-LAN ping; disconnect a link in the exercise and record the observed reconvergence separately.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Enterprise network capstone](../10-enterprise-homelab-capstone/README.md) · [All cases](../../../docs/project-index.md)
