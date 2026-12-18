# Linux validation and rollback

```bash
sudo netplan generate
sudo netplan try
ip -br -4 addr
ip route get 1.1.1.1
ping -c 4 1.1.1.1
resolvectl status
resolvectl query ubuntu.com
ss -tn state established
```

Check new route and DNS link; preserve console access. If a trial fails, inspect whether the configuration reverted and restore the known-good file if necessary. Reconnect the previous guest NIC only as needed to recover access. The public test destination is not a lab identifier.
