# Auto Created Fields In Odoo 17

Casharkan wuxuu ku jiraa module-ka `hospital_management`.

## Model-ka Casharka

File:

```text
custom_addons/hospital_management/models/auto_fields.py
```

Model:

```python
class HospitalAutoFieldDemo(models.Model):
    _name = "hospital.auto.field.demo"
    _description = "Hospital Auto Created Fields Demo"
```

PostgreSQL table:

```text
hospital_auto_field_demo
```

## Auto Created Fields

Odoo si automatic ah ayuu model-kan ugu darayaa:

```text
id
create_uid
create_date
write_uid
write_date
display_name
```

## Physical Fields

Kuwani PostgreSQL table columns ayay yihiin:

```text
id
create_uid
create_date
write_uid
write_date
name
update_counter
stored_summary
```

## Virtual Fields

Kuwani Odoo ORM/UI ayay ka muuqdaan, laakiin PostgreSQL column ahaan kuma jiraan:

```text
display_name
virtual_summary
```

## store=True Example

Virtual computed field:

```python
virtual_summary = fields.Char(compute="_compute_summary")
```

Stored computed field:

```python
stored_summary = fields.Char(compute="_compute_summary", store=True)
```

`stored_summary` PostgreSQL table ayuu geli doonaa. `virtual_summary` table-ka kuma jiri doono.

## UI Test

View/menu file:

```text
custom_addons/hospital_management/views/auto_fields.xml
```

1. Upgrade module-ka.
2. Fur browser-ka:

```text
http://127.0.0.1:8099/web
```

3. Tag:

```text
Hospital > Auto Fields
```

4. Create record cusub.
5. Save.
6. Fiiri fields-kan:

```text
id
display_name
create_uid
create_date
write_uid
write_date
```

7. Taabo button-ka:

```text
Update Write Fields
```

8. Reload form-ka kadib fiiri:

```text
write_uid
write_date
update_counter
```

`create_uid` iyo `create_date` ma beddelmayaan. `write_uid` iyo `write_date` way update garoobayaan.

## PostgreSQL Test

Terminal:

```bash
sudo -u postgres psql
```

Ama haddii user-kaaga PostgreSQL yahay current Linux user:

```bash
psql -d Test
```

Kadib:

```sql
\d hospital_auto_field_demo
```

Ama query:

```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'hospital_auto_field_demo'
ORDER BY ordinal_position;
```

Waxaad arki doontaa `stored_summary`, laakiin ma arki doontid `display_name` iyo `virtual_summary`.

## Important Point

`display_name` UI-ga wuu ka muuqdaa, laakiin database column ma aha. Waa virtual field ay Odoo compute gareyso marka loo baahdo.
