[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Linux resource monitoring & latency investigation

| Technical focus | Documented outcome / scope |
|---|---|
| top, free, CPU/memory triage | Point-in-time baseline captured |

> Personal homelab case study · Point-in-time baseline captured

## Objective
Establish a resource baseline before changing allocated CPU or memory in response to reported intermittent lag.

| Metric | Observed snapshot |
|---|---:|
| Dedicated server process CPU | 6.0% |
| Resident memory | 1.7 GiB |
| Guest total RAM | 7.2 GiB |
| Guest available RAM | 5.2 GiB |
| Swap used | 0 B of 4.0 GiB |

No obvious memory pressure or CPU saturation was visible in the sample. A single snapshot does not exclude spikes, network loss, latency or client synchronization issues.

## Next validation
Sample resources across active workload periods, measure client-to-server latency and loss, inspect host network utilization, and adjust resources only when supported by measured bottlenecks.

## Selected evidence

![02 guest memory and swap snapshot](evidence/02_guest_memory_and_swap_snapshot.png)


## Additional evidence (historical, public-safe excerpts)

- [Observed workload process CPU and memory snapshot.](evidence/process-utilization.jpg)

## Next acceptance check (proposed)

Capture repeated CPU, memory and network measurements during an observed lag interval; compare against an idle baseline and record sampling cadence before sizing changes.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Backup & recovery automation](../backup-recovery-automation/README.md) · [Next: Linux performance and log analysis](../linux-performance-log-analysis/README.md) · [All cases](../../../docs/project-index.md)
