# HomeLab Command Center

> Personal homelab case study · Working desktop application; database tests included

## Overview
A local infrastructure inventory application centralizing physical hosts, virtual machines, VLANs, OS records, services, maintenance and backup history. Created as a university database project with AI-assisted schema, application and testing development; published here as a reproducible public portfolio edition.

It uses illustrative records only. It does not connect to live devices, perform remote administration or collect telemetry.

## Run locally
Python 3.10+ with Tkinter and SQLite is required (on some Linux distributions, install the distribution's Tk package). No Python third-party packages are needed.

```bash
python app.py
python test_database.py
```

On Windows, use `Start_Windows.bat` and `Test_Windows.bat`. The app generates a local SQLite file on first launch; it is intentionally not tracked. See `sql/sqlite_create_seed_reports.sql` for the schema and seed data and `sql/test_queries.sql` for example queries.

## Data model
```mermaid
erDiagram
    OPERATING_SYSTEMS ||--o{ PHYSICAL_HOSTS : runs
    OPERATING_SYSTEMS ||--o{ VIRTUAL_MACHINES : runs
    VLANS ||--o{ PHYSICAL_HOSTS : assigns
    VLANS ||--o{ VIRTUAL_MACHINES : assigns
    PHYSICAL_HOSTS ||--o{ VIRTUAL_MACHINES : hosts
    PHYSICAL_HOSTS ||--o{ HOST_SERVICES : provides
    SERVICES ||--o{ HOST_SERVICES : assigned
    VIRTUAL_MACHINES ||--o{ VM_SERVICES : provides
    SERVICES ||--o{ VM_SERVICES : assigned
    VIRTUAL_MACHINES ||--o{ BACKUPS : has
    LAB_USERS ||--o{ MAINTENANCE_RECORDS : performs
    PHYSICAL_HOSTS |o--o{ MAINTENANCE_RECORDS : target
    VIRTUAL_MACHINES |o--o{ MAINTENANCE_RECORDS : target
```

Ten related tables; many-to-many service assignments via composite-key junction tables. Maintenance targets either a physical host or a VM, not both. Seven SQL reporting views support search and filtering, including host/VM master-detail.

## Validation
Tests use temporary databases and cover seed counts, joins, foreign keys, composite keys, invalid ports, maintenance targets, constraints, parameterized filtering, CRUD, persistence, and integrity.

## Limitations
The local UI is not an authenticated multi-user CMDB. All credentials, real network addresses, actual database files, raw screenshots, and school submission bundles are excluded. The originally planned MySQL/web backend is not represented as completed.

[Return to portfolio](../../../README.md)


## Additional evidence (historical, public-safe excerpts)

- [Create a synthetic service record, original application UI.](evidence/add-test-service.jpg)
- [Edit the synthetic record, original application UI.](evidence/edit-test-service.jpg)
- [Historical application test run, title bar excluded.](evidence/windows-test-results.jpg)
