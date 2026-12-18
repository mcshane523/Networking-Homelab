# Secure-shell troubleshooting runbook

Illustrative commands; replace placeholders only in an authorized private lab. Do not commit keys or fingerprints.

```powershell
# Verify the private key can derive its public counterpart without printing it.
ssh-keygen -y -f <private-key-path> | Out-Null
# Inspect verbose client behavior with the intended identity only.
ssh -vvv -o IdentitiesOnly=yes -i <private-key-path> <account>@<firewall-address>
```

Check that the host key matches a trusted console fingerprint before accepting it. `Server accepts key` in verbose output is not proof that signing or authentication succeeded. Inspect SSHGuard logs/table and allow legitimate temporary blocks to expire; avoid repeated failed attempts. Preserve an existing console or GUI recovery path. Never disable authentication or expose administration to WAN for convenience.
