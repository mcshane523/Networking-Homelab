-- SQLite desktop application schema, seed data, views and reports.
PRAGMA foreign_keys = ON;
-- A. Table definitions
CREATE TABLE operating_systems (
os_id INT NOT NULL PRIMARY KEY,
os_name VARCHAR(80) NOT NULL,
os_version VARCHAR(50) NOT NULL,
vendor VARCHAR(80) NOT NULL,
CONSTRAINT uq_os_name_version UNIQUE (os_name, os_version)
);

CREATE TABLE vlans (
vlan_id INT NOT NULL PRIMARY KEY,
vlan_number INT NOT NULL UNIQUE,
vlan_name VARCHAR(80) NOT NULL,
subnet_cidr VARCHAR(45) NOT NULL,
default_gateway VARCHAR(45) NOT NULL,
CONSTRAINT chk_vlan_number CHECK (vlan_number BETWEEN 1 AND 4094)
);

CREATE TABLE physical_hosts (
host_id INT NOT NULL PRIMARY KEY,
hostname VARCHAR(80) NOT NULL UNIQUE,
device_type VARCHAR(35) NOT NULL,
management_ip VARCHAR(45) NOT NULL UNIQUE,
os_id INT NOT NULL,
vlan_id INT NOT NULL,
primary_role VARCHAR(100) NOT NULL,
operational_status VARCHAR(15) NOT NULL,
CONSTRAINT fk_host_os FOREIGN KEY (os_id) REFERENCES operating_systems(os_id),
CONSTRAINT fk_host_vlan FOREIGN KEY (vlan_id) REFERENCES vlans(vlan_id),
CONSTRAINT chk_host_status CHECK (operational_status IN ('Online', 'Offline', 'Maintenance', 'Retired'))
);

CREATE TABLE virtual_machines (
vm_id INT NOT NULL PRIMARY KEY,
vm_name VARCHAR(80) NOT NULL UNIQUE,
host_id INT NOT NULL,
os_id INT NOT NULL,
vlan_id INT NULL,
ip_address VARCHAR(45) UNIQUE,
virtual_cpus INT NOT NULL,
memory_gb DECIMAL(6,1) NOT NULL,
disk_gb DECIMAL(8,1) NOT NULL,
server_role VARCHAR(100) NOT NULL,
vm_status VARCHAR(15) NOT NULL,
CONSTRAINT fk_vm_host FOREIGN KEY (host_id) REFERENCES physical_hosts(host_id),
CONSTRAINT fk_vm_os FOREIGN KEY (os_id) REFERENCES operating_systems(os_id),
CONSTRAINT fk_vm_vlan FOREIGN KEY (vlan_id) REFERENCES vlans(vlan_id),
CONSTRAINT chk_vm_cpus CHECK (virtual_cpus BETWEEN 1 AND 128),
CONSTRAINT chk_vm_memory CHECK (memory_gb > 0),
CONSTRAINT chk_vm_disk CHECK (disk_gb > 0),
CONSTRAINT chk_vm_status CHECK (vm_status IN ('Running', 'Stopped', 'Paused', 'Offline', 'Maintenance', 'Retired'))
);

CREATE TABLE lab_users (
user_id INT NOT NULL PRIMARY KEY,
username VARCHAR(80) NOT NULL UNIQUE,
access_role VARCHAR(30) NOT NULL,
account_status VARCHAR(12) NOT NULL,
CONSTRAINT chk_user_role CHECK (access_role IN ('Administrator', 'Operator', 'Read Only')),
CONSTRAINT chk_user_status CHECK (account_status IN ('Active', 'Disabled'))
);

CREATE TABLE services (
 service_id INT NOT NULL PRIMARY KEY,
 service_name VARCHAR(100) NOT NULL UNIQUE,
 description VARCHAR(160) NOT NULL
);

CREATE TABLE vm_services (
 vm_id INT NOT NULL,
 service_id INT NOT NULL,
 port_number INT NOT NULL CHECK (port_number BETWEEN 1 AND 65535),
 transport_protocol VARCHAR(3) NOT NULL CHECK (transport_protocol IN ('TCP','UDP')),
 service_status VARCHAR(12) NOT NULL CHECK (service_status IN ('Running','Stopped')),
 PRIMARY KEY (vm_id, service_id),
 FOREIGN KEY (vm_id) REFERENCES virtual_machines(vm_id),
 FOREIGN KEY (service_id) REFERENCES services(service_id)
);

CREATE TABLE host_services (
 host_id INT NOT NULL,
 service_id INT NOT NULL,
 port_number INT NOT NULL CHECK (port_number BETWEEN 1 AND 65535),
 transport_protocol VARCHAR(3) NOT NULL CHECK (transport_protocol IN ('TCP','UDP')),
 service_status VARCHAR(12) NOT NULL CHECK (service_status IN ('Running','Stopped')),
 PRIMARY KEY (host_id, service_id),
 FOREIGN KEY (host_id) REFERENCES physical_hosts(host_id),
 FOREIGN KEY (service_id) REFERENCES services(service_id)
);

CREATE TABLE backups (
backup_id INT NOT NULL PRIMARY KEY,
vm_id INT NOT NULL,
backup_time DATETIME NOT NULL,
backup_type VARCHAR(15) NOT NULL,
storage_target VARCHAR(100) NOT NULL,
backup_status VARCHAR(12) NOT NULL,
backup_size_gb DECIMAL(8,2) NOT NULL,
CONSTRAINT fk_backup_vm FOREIGN KEY (vm_id) REFERENCES virtual_machines(vm_id),
CONSTRAINT chk_backup_type CHECK (backup_type IN ('Full', 'Incremental')),
CONSTRAINT chk_backup_status CHECK (backup_status IN ('Success', 'Failed')),
CONSTRAINT chk_backup_size CHECK (backup_size_gb >= 0)
);

CREATE TABLE maintenance_records (
maintenance_id INT NOT NULL PRIMARY KEY,
host_id INT NULL,
vm_id INT NULL,
performed_by_user_id INT NOT NULL,
maintenance_time DATETIME NOT NULL,
activity VARCHAR(160) NOT NULL,
outcome VARCHAR(15) NOT NULL,
CONSTRAINT fk_maintenance_host FOREIGN KEY (host_id) REFERENCES physical_hosts(host_id),
CONSTRAINT fk_maintenance_vm FOREIGN KEY (vm_id) REFERENCES virtual_machines(vm_id),
CONSTRAINT fk_maintenance_user FOREIGN KEY (performed_by_user_id) REFERENCES lab_users(user_id),
CONSTRAINT chk_maintenance_target CHECK (
(host_id IS NOT NULL AND vm_id IS NULL) OR
(host_id IS NULL AND vm_id IS NOT NULL)
),
CONSTRAINT chk_maintenance_outcome CHECK (outcome IN ('Completed', 'Pending', 'Failed'))
);
-- B. Sample records
INSERT INTO operating_systems (os_id, os_name, os_version, vendor) VALUES
(1, 'Proxmox VE', '8.x', 'Proxmox Server Solutions'),
(2, 'pfSense CE', '2.8.1', 'Netgate'),
(3, 'Windows Server', '2025', 'Microsoft'),
(4, 'Windows 11', '24H2', 'Microsoft'),
(5, 'Ubuntu Server', '24.04 LTS', 'Canonical');
INSERT INTO vlans (vlan_id, vlan_number, vlan_name, subnet_cidr, default_gateway) VALUES
(1, 1, 'Primary HomeLab LAN', '192.0.2.0/24', '192.0.2.1'),
(2, 20, 'Isolated Test VLAN', '198.51.100.0/24', '198.51.100.1');
INSERT INTO physical_hosts
(host_id, hostname, device_type, management_ip, os_id, vlan_id, primary_role, operational_status) VALUES
(1, 'demo-pve-a', 'Mini PC', '192.0.2.10', 1, 1, 'Virtualization host', 'Online'),
(2, 'demo-pve-b', 'Mini PC', '192.0.2.11', 1, 1, 'Virtualization host', 'Online'),
(3, 'demo-firewall', 'Firewall appliance', '192.0.2.1', 2, 1, 'Gateway and firewall', 'Online');
INSERT INTO virtual_machines
(vm_id, vm_name, host_id, os_id, vlan_id, ip_address, virtual_cpus,
memory_gb, disk_gb, server_role, vm_status) VALUES
(1, 'DEMO-DC', 1, 3, 1, '192.0.2.50', 4, 8.0, 100.0, 'Active Directory and DNS', 'Running'),
(2, 'DEMO-CLIENT', 1, 4, 1, '192.0.2.60', 2, 6.0, 80.0, 'Domain-joined test client', 'Running'),
(3, 'DEMO-LINUX', 2, 5, 1, '192.0.2.70', 2, 4.0, 60.0, 'Linux administration', 'Stopped'),
(4, 'DEMO-MONITOR', 2, 5, 2, '198.51.100.10', 2, 4.0, 50.0, 'Monitoring test server', 'Running');
INSERT INTO lab_users (user_id, username, access_role, account_status) VALUES
(1, 'lab_admin', 'Administrator', 'Active'),
(2, 'lab_operator', 'Operator', 'Active'),
(3, 'audit_viewer', 'Read Only', 'Disabled');
INSERT INTO services VALUES (1,'DNS','Name resolution'), (2,'LDAP','Directory access'), (3,'RDP','Remote desktop'), (4,'SSH','Remote shell'), (5,'HTTPS Admin','Web administration'), (6,'Metrics Dashboard','Monitoring interface');
INSERT INTO vm_services VALUES (1,1,53,'UDP','Running'),(1,2,389,'TCP','Running'),(2,3,3389,'TCP','Running'),(3,4,22,'TCP','Stopped'),(4,6,3000,'TCP','Running'),(4,1,53,'UDP','Running'),(4,4,22,'TCP','Running');
INSERT INTO host_services VALUES (3,5,443,'TCP','Running'),(1,4,22,'TCP','Running'),(2,4,22,'TCP','Running');
INSERT INTO backups
(backup_id, vm_id, backup_time, backup_type, storage_target, backup_status, backup_size_gb) VALUES
(1, 1, '2026-10-18 02:00:00', 'Full', 'Proxmox Backup Storage', 'Success', 19.20),
(2, 2, '2026-10-18 02:30:00', 'Full', 'Proxmox Backup Storage', 'Success', 11.40),
(3, 3, '2026-10-19 01:15:00', 'Full', 'Local NAS', 'Failed', 0.00),
(4, 1, '2026-10-20 02:00:00', 'Incremental', 'Proxmox Backup Storage', 'Success', 2.70),
(5, 4, '2026-10-20 03:10:00', 'Full', 'Local NAS', 'Success', 8.15),
(6, 3, '2026-10-21 01:15:00', 'Full', 'Local NAS', 'Success', 6.35);
INSERT INTO maintenance_records
(maintenance_id, host_id, vm_id, performed_by_user_id, maintenance_time, activity, outcome) VALUES
(1, 1, NULL, 1, '2026-10-12 12:00:00', 'Review Proxmox updates', 'Completed'),
(2, NULL, 1, 1, '2026-10-14 09:30:00', 'Confirm domain controller DNS', 'Completed'),
(3, 3, NULL, 2, '2026-10-16 16:45:00', 'Review firewall rules', 'Completed'),
(4, NULL, 3, 2, '2026-10-21 14:00:00', 'Investigate failed backup', 'Pending'),
(5, NULL, 4, 1, '2026-10-22 11:15:00', 'Check monitoring dashboard', 'Completed');
-- C. All-table SELECTs
SELECT * FROM operating_systems;
SELECT * FROM vlans;
SELECT * FROM physical_hosts;
SELECT * FROM virtual_machines;
SELECT * FROM lab_users;
SELECT * FROM services;
SELECT * FROM vm_services;
SELECT * FROM host_services;
SELECT * FROM backups;
SELECT * FROM maintenance_records;
-- D. JOIN queries
-- VM inventory: Connect VMs to physical hosts, OS and optional VLAN.
SELECT v.vm_id, v.vm_name, h.hostname, o.os_name, o.os_version,
 l.vlan_number, l.vlan_name, v.ip_address, v.vm_status
FROM virtual_machines v JOIN physical_hosts h ON h.host_id=v.host_id
JOIN operating_systems o ON o.os_id=v.os_id
LEFT JOIN vlans l ON l.vlan_id=v.vlan_id;
-- Physical host configuration: Display host, OS and management network.
SELECT h.hostname,h.device_type,h.management_ip,o.os_name,
 o.os_version,l.vlan_number,h.operational_status
FROM physical_hosts h JOIN operating_systems o ON h.os_id=o.os_id
JOIN vlans l ON h.vlan_id=l.vlan_id;
-- VM service assignments: Show every associative row and attributes from both parent tables.
SELECT v.vm_id,v.vm_name,v.vm_status,s.service_id,s.service_name,
 s.description,a.port_number,a.transport_protocol,a.service_status
FROM vm_services a JOIN virtual_machines v ON a.vm_id=v.vm_id
JOIN services s ON a.service_id=s.service_id;
-- Host service assignments: Show every host-service association and both parent records.
SELECT h.host_id,h.hostname,h.operational_status,s.service_id,
 s.service_name,s.description,a.port_number,a.transport_protocol,a.service_status
FROM host_services a JOIN physical_hosts h ON a.host_id=h.host_id
JOIN services s ON a.service_id=s.service_id;
-- Backup health: Link backup events to the protected VM and its host.
SELECT b.backup_id,v.vm_name,h.hostname,b.backup_time,b.backup_type,
 b.backup_status,b.backup_size_gb,b.storage_target
FROM backups b JOIN virtual_machines v ON b.vm_id=v.vm_id
JOIN physical_hosts h ON v.host_id=h.host_id;
-- Maintenance history: Show maintenance activity, responsible user and either target.
SELECT m.maintenance_id,u.username,v.vm_name,h.hostname,
 m.maintenance_time,m.activity,m.outcome
FROM maintenance_records m JOIN lab_users u ON m.performed_by_user_id=u.user_id
LEFT JOIN virtual_machines v ON m.vm_id=v.vm_id
LEFT JOIN physical_hosts h ON m.host_id=h.host_id;
-- VLAN utilization: Count VMs per VLAN, including empty VLANs.
SELECT l.vlan_number,l.vlan_name,l.subnet_cidr,COUNT(v.vm_id) AS vm_count
FROM vlans l LEFT JOIN virtual_machines v ON l.vlan_id=v.vlan_id
GROUP BY l.vlan_id,l.vlan_number,l.vlan_name,l.subnet_cidr;
-- E. Reusable views
CREATE VIEW vw_vm_inventory AS
SELECT v.vm_id, v.vm_name, h.hostname, o.os_name, o.os_version,
 l.vlan_number, l.vlan_name, v.ip_address, v.vm_status
FROM virtual_machines v JOIN physical_hosts h ON h.host_id=v.host_id
JOIN operating_systems o ON o.os_id=v.os_id
LEFT JOIN vlans l ON l.vlan_id=v.vlan_id;
SELECT * FROM vw_vm_inventory;
CREATE VIEW vw_host_inventory AS
SELECT h.hostname,h.device_type,h.management_ip,o.os_name,
 o.os_version,l.vlan_number,h.operational_status
FROM physical_hosts h JOIN operating_systems o ON h.os_id=o.os_id
JOIN vlans l ON h.vlan_id=l.vlan_id;
SELECT * FROM vw_host_inventory;
CREATE VIEW vw_vm_services AS
SELECT v.vm_id,v.vm_name,v.vm_status,s.service_id,s.service_name,
 s.description,a.port_number,a.transport_protocol,a.service_status
FROM vm_services a JOIN virtual_machines v ON a.vm_id=v.vm_id
JOIN services s ON a.service_id=s.service_id;
SELECT * FROM vw_vm_services;
CREATE VIEW vw_host_services AS
SELECT h.host_id,h.hostname,h.operational_status,s.service_id,
 s.service_name,s.description,a.port_number,a.transport_protocol,a.service_status
FROM host_services a JOIN physical_hosts h ON a.host_id=h.host_id
JOIN services s ON a.service_id=s.service_id;
SELECT * FROM vw_host_services;
CREATE VIEW vw_backup_health AS
SELECT b.backup_id,v.vm_name,h.hostname,b.backup_time,b.backup_type,
 b.backup_status,b.backup_size_gb,b.storage_target
FROM backups b JOIN virtual_machines v ON b.vm_id=v.vm_id
JOIN physical_hosts h ON v.host_id=h.host_id;
SELECT * FROM vw_backup_health;
CREATE VIEW vw_maintenance_history AS
SELECT m.maintenance_id,u.username,v.vm_name,h.hostname,
 m.maintenance_time,m.activity,m.outcome
FROM maintenance_records m JOIN lab_users u ON m.performed_by_user_id=u.user_id
LEFT JOIN virtual_machines v ON m.vm_id=v.vm_id
LEFT JOIN physical_hosts h ON m.host_id=h.host_id;
SELECT * FROM vw_maintenance_history;
CREATE VIEW vw_vlan_utilization AS
SELECT l.vlan_number,l.vlan_name,l.subnet_cidr,COUNT(v.vm_id) AS vm_count
FROM vlans l LEFT JOIN virtual_machines v ON l.vlan_id=v.vlan_id
GROUP BY l.vlan_id,l.vlan_number,l.vlan_name,l.subnet_cidr;
SELECT * FROM vw_vlan_utilization;
-- F. Filtered and aggregate reports
-- VMs on a selected host: Example host filter.
SELECT * FROM vw_vm_inventory WHERE hostname='demo-pve-a';
-- VMs without recent successful backups: Example 7-day window ending October 22, 2026.
-- Historical sample dates make this demonstration reproducible; not a current health check.
SELECT v.vm_name FROM virtual_machines v WHERE v.vm_status <> 'Retired'
AND NOT EXISTS (SELECT 1 FROM backups b WHERE b.vm_id=v.vm_id
 AND b.backup_status='Success' AND b.backup_time >= '2026-10-15'
 AND b.backup_time < '2026-10-22');
-- Services on a selected VM: List service assignments for the sample domain controller.
SELECT * FROM vw_vm_services WHERE vm_name='DEMO-DC';
-- VMs grouped by VLAN: List VM and VLAN details; unassigned VMs remain visible.
SELECT * FROM vw_vm_inventory ORDER BY vlan_number,vm_name;
-- Offline, maintenance or stopped systems: Combine physical and virtual system status reports.
SELECT hostname AS asset,operational_status AS status FROM physical_hosts
WHERE operational_status IN ('Offline','Maintenance')
UNION ALL SELECT vm_name,vm_status FROM virtual_machines
WHERE vm_status IN ('Offline','Maintenance','Stopped');
-- Running VMs: Filter active virtual machines.
SELECT vm_name,ip_address,server_role FROM virtual_machines WHERE vm_status='Running';
-- Failed backups: Identify backup failures.
SELECT backup_id,vm_id,backup_time,backup_status FROM backups WHERE backup_status='Failed';
-- Stopped services: Filter VM and host service assignments.
SELECT vm_name AS asset,service_name FROM vw_vm_services WHERE service_status='Stopped'
UNION ALL SELECT hostname,service_name FROM vw_host_services WHERE service_status='Stopped';
-- Isolated VLAN: Filter VMs by VLAN number.
SELECT vm_name,ip_address FROM vw_vm_inventory WHERE vlan_number=20;
-- VM count by host: Include hosts without guests.
SELECT h.hostname,COUNT(v.vm_id) AS total_vms FROM physical_hosts h
LEFT JOIN virtual_machines v ON v.host_id=h.host_id GROUP BY h.host_id,h.hostname;
-- Backup totals: Summarize size and count by outcome.
SELECT backup_status,COUNT(*) AS backup_count,SUM(backup_size_gb) AS total_backup_gb
FROM backups GROUP BY backup_status;
-- Service assignment status totals: Aggregate both types of deployment.
SELECT service_status,COUNT(*) AS assignment_count FROM (
 SELECT service_status FROM vm_services UNION ALL SELECT service_status FROM host_services
) a GROUP BY service_status;
-- Maintenance totals: Count events by outcome.
SELECT outcome,COUNT(*) AS event_count FROM maintenance_records GROUP BY outcome;

