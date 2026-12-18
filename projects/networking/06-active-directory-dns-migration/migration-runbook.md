# Domain controller migration runbook (sanitized reference)

1. Confirm an AD-aware system-state backup and recovery console; inventory DNS and clients. Record current gateway and adapter settings privately.
2. Baseline `dcdiag /q` and `dcdiag /test:dns /v`.
3. On the new adapter, stage an unused address with DNS registration disabled; test gateway reachability from that address, and query the AD DNS listener directly.
4. In a controlled outage window configure the new route, set DNS to the authoritative internal DC, switch DNS registration to the new interface and disable the original NIC.
5. `ipconfig /flushdns`, `ipconfig /registerdns`, `nltest /dsregdns`. Review forward records, stale A/AAAA records and SRV records; run `dcdiag /q` and a full DNS test.
6. Repoint domain clients; verify DC discovery and secure channel from clients.

Rollback: use console, re-enable legacy interface, restore original gateway/DNS and registration settings, remove conflicting new default route, and recheck authoritative DNS records. Do not blindly remove records or restore a VM snapshot as an AD recovery strategy. Example assumes a single DC; multi-DC environments require replication-aware planning. Full backup/rollback execution was not demonstrated in the source.
