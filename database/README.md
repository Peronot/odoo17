# Test database backup

This directory contains the PostgreSQL custom-format dump and Odoo filestore
for the `Test` development database.

Restore the database with:

```bash
createdb Test
pg_restore --no-owner --no-privileges --dbname=Test database/Test.dump
```

Restore the filestore under the Odoo data directory:

```bash
tar -xzf database/Test_filestore.tar.gz -C ~/.local/share/Odoo/filestore
```
