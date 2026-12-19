[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Defensive security research](../../../docs/project-index.md#defensive-security-research)

![Defensive security research — 5 documented cases in this track](../../../assets/portfolio/security-research.svg)

# Server hardening and monitoring implementation plan

| Technical focus | Documented outcome / scope |
|---|---|
| Baselines, least privilege, logging, recovery | Academic design; deployment not claimed |

**Academic architecture and rollout deliverable · proposed controls, not deployed**

## Objective
Design a repeatable, staged server security baseline with measurable evidence and rollback criteria.

| Workstream | Proposed approach | Proposed verification |
|---|---|---|
| Inventory | Identify owners, workloads, dependencies and baseline versions | Reviewed inventory and exception list |
| Hardening | Disable unused services; apply secure configuration and role separation | Baseline comparison and approved exceptions |
| Identity | Least privilege, separate privileged identities, MFA where supported | Access reviews and login testing |
| Patching | Test updates, pilot changes, maintain rollback options | Patch inventory, change records |
| Visibility | Centralize relevant service/security logs and watch resource health | Synthetic alert and ingestion tests |
| Recovery | Maintain backups and conduct periodic restoration drills | Restore evidence and recorded recovery time |

## Proposed six-week rollout
1. Establish inventory, risk priorities and change windows.
2. Build the hardening baseline in a controlled test environment.
3. Pilot privileged access and patch procedures.
4. Introduce telemetry and alert routing.
5. Exercise backup recovery and incident escalation.
6. Review acceptance results and approve next phase.

The coursework proposed critical-alert acknowledgement and scheduled recovery objectives. These were planning targets, not measured service levels. No tool deployment or production change is claimed.

## Next acceptance check (proposed)

Pilot the proposed baseline on a disposable machine, test access and a benign alert, document approved exceptions and prove rollback before considering rollout.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Next: Digital forensics and incident response](../digital-forensics-incident-response/README.md) · [All cases](../../../docs/project-index.md)
