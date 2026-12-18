# Configuration recovery checklist

Observed: a complete encrypted firewall configuration backup was downloaded after validation. No restore was performed.

- Back up configuration before changes and after successful validation.
- Store the encrypted backup and its password separately; restrict access to both. Do not include either in source control.
- Record version and interface assignments privately before restoration.
- Restore only during an authorized maintenance window with local console access; test DNS, routing, management and policy after restore.
- Use a separate lab instance for a restore drill when possible.

Reference: [Netgate documentation](https://docs.netgate.com/pfsense/en/latest/).
