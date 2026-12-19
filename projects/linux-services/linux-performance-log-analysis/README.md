[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Linux performance monitoring and log analysis

| Technical focus | Documented outcome / scope |
|---|---|
| Resource monitoring and OS logs | Point-in-time monitoring captured |

**Hands-on server administration coursework · historical evidence**

## Objective
Establish a point-in-time resource baseline, verify SSH process activity and inspect operating system logs for storage and service events.

## Work performed
- Reviewed filesystem utilization using disk-usage reporting.
- Inspected the SSH daemon's process and resource columns.
- Observed CPU, RAM, swap, load averages and task counts in `top`; changed its refresh interval from 3 seconds to 0.5 seconds.
- Filtered kernel storage messages and reviewed the system log.

## Validation and limits
A historical capture reports a low-load snapshot with idle CPU and unused swap. This confirms that monitoring tools were operating, not long-term workload sizing or absence of incidents. Original terminal excerpts, stripped of private host/user names and exercise text, are retained where safe.

## Independent operational reference
```sh
df -h
free -h
top
ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head
journalctl -k -p warning --since today
systemctl status ssh --no-pager
```
Use the native logging stack available to the distribution and record timestamps and baselines before remediation.


## Additional evidence (historical, public-safe excerpts)

- [Original top output, cropped to the monitoring panel.](evidence/live-resource-snapshot.jpg)

## Next acceptance check (proposed)

Collect repeated resource samples over a defined window and correlate time-bounded system logs against a known workload. Avoid exporting full journal data or changing services on the basis of one sample.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Linux resource monitoring & latency investigation](../resource-monitoring/README.md) · [Next: Linux archive and restore](../linux-archive-restore-validation/README.md) · [All cases](../../../docs/project-index.md)
