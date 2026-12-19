[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Defensive security research](../../../docs/project-index.md#defensive-security-research)

![Defensive security research — 5 documented cases in this track](../../../assets/portfolio/security-research.svg)

# Software supply-chain security | SolarWinds case study

| Technical focus | Documented outcome / scope |
|---|---|
| Third-party trust and defensive controls | Historical research case study |

**Academic case analysis · retrospective defensive research**

## Objective
Analyze the consequences of trusting third-party software distribution and identify defensive controls for enterprise operations.

## Lessons
- Software update trust is not equivalent to trust in all resulting runtime behavior.
- Restrict service-account privileges and administrative access.
- Monitor identity, endpoint and network behavior, particularly unexpected changes involving high-trust applications.
- Establish asset and dependency inventories, vendor risk review, incident escalation and communications plans.
- Prepare recovery plans that distinguish replacing a compromised component from restoring confidence in identities and connected systems.

## Reference material in the original academic research
- [CISA Emergency Directive 21-01](https://www.cisa.gov/emergency-directive-21-01)
- [GAO report GAO-22-104746](https://www.gao.gov/products/gao-22-104746)

This is a retrospective synthesis, not reproduction of exploit steps or an original investigation. It does not claim monitoring systems were installed or vendor controls independently tested.

## Next acceptance check (proposed)

Use a disposable application with pinned dependencies to document the inventory, review an update, test regressions and verify a rollback. Do not claim this recreates the historical incident.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Cyber governance and compliance tabletop](../governance-compliance-tabletop/README.md) · [Next: Passive reconnaissance methodology](../passive-reconnaissance-methodology/README.md) · [All cases](../../../docs/project-index.md)
