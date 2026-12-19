# Infrastructure incident triage

[Portfolio](../README.md) · [Project index](project-index.md) · [Skills map](skills-map.md) · [Validation register](validation-register.md)


A generic operational playbook distilled from broad infrastructure administration practices. No actual organization, customer, live endpoint or production configuration is represented.

## Workflow
1. Confirm the symptom, affected scope, timestamp and service ownership; preserve monitoring evidence.
2. Check physical/virtual connectivity, DNS, routes, application reachability, resource saturation and recent changes.
3. Identify the least disruptive intervention and authorized change/rollback plan.
4. Verify recovery at the service boundary and from an authorized client; capture before/after evidence and communicate outstanding risks.

| Domain | Read-only first checks | Interpretation |
|---|---|---|
| Linux | `uptime`, `free -h`, `df -h`, `ip route`, `ss -lntup`, `systemctl status SERVICE` | Separate resource pressure, network path and service state |
| Windows | `Get-Service`, `Get-NetIPConfiguration`, `Resolve-DnsName`, `Test-NetConnection` | Verify DNS, interface and TCP behavior before changing policy |
| Containers | `docker ps`, `docker logs --tail 100 CONTAINER`, `docker stats --no-stream` | Distinguish runtime health and application failure |
| Kubernetes | `kubectl get nodes`, `kubectl get pods -n NAMESPACE`, `kubectl describe pod POD -n NAMESPACE` | Check scheduling, readiness, events and resource constraints |
| Network | Interface counters, routing table, DNS and scoped packet-loss checks | Isolate link, path, name-resolution and policy issues |

Perform only authorized diagnostics; sanitize logs before sharing. Do not assume reboot, restart, firewall bypass or credential resets are safe remediation. Record the reason, approvals and verification for any necessary change.
