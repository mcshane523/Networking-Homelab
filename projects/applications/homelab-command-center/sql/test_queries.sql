-- Run in the supplied SQLite demo database, or in a fresh initialized copy.
PRAGMA foreign_keys = ON;
PRAGMA foreign_key_check; -- expected: no rows
PRAGMA integrity_check; -- expected: ok
SELECT 'operating_systems' AS table_name, COUNT(*) AS row_count FROM operating_systems
UNION ALL SELECT 'vlans', COUNT(*) FROM vlans
UNION ALL SELECT 'physical_hosts', COUNT(*) FROM physical_hosts
UNION ALL SELECT 'virtual_machines', COUNT(*) FROM virtual_machines
UNION ALL SELECT 'lab_users', COUNT(*) FROM lab_users
UNION ALL SELECT 'services', COUNT(*) FROM services
UNION ALL SELECT 'vm_services', COUNT(*) FROM vm_services
UNION ALL SELECT 'host_services', COUNT(*) FROM host_services
UNION ALL SELECT 'backups', COUNT(*) FROM backups
UNION ALL SELECT 'maintenance_records', COUNT(*) FROM maintenance_records;
-- Two VMs provide DNS; DEMO-DC provides two services.
SELECT * FROM vw_vm_services WHERE service_name='DNS';
SELECT * FROM vw_vm_services WHERE vm_name='DEMO-DC';
SELECT * FROM vw_host_services;
SELECT * FROM vw_vm_inventory;
SELECT * FROM vw_host_inventory;
SELECT * FROM vw_backup_health WHERE backup_status='Failed';
SELECT * FROM vw_maintenance_history;
SELECT * FROM vw_vlan_utilization;
-- User-selected criteria (same predicates as the app's parameterized SQL):
SELECT * FROM vw_vm_inventory WHERE vm_status='Stopped';
SELECT * FROM vw_vm_services WHERE service_name='DNS';
SELECT * FROM vw_backup_health WHERE backup_status='Failed';
-- Master-detail: select host master and its VM details.
SELECT * FROM vw_host_inventory WHERE hostname='demo-pve-a';
SELECT * FROM vw_vm_inventory WHERE hostname='demo-pve-a';
-- Summary: counts of VMs per VLAN, including empty VLANs.
SELECT * FROM vw_vlan_utilization;
