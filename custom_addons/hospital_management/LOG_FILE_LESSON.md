# How to Create Log File in Odoo 17

Casharkan wuxuu tusayaa sida logs-ka Odoo loogu kaydiyo file gaar ah.

## Files La Sameeyay

Root folder-ka Odoo:

```text
logs/
start_hospital_logfile.sh
watch_hospital_logfile.sh
weblearns-logfile.conf
start_hospital_logfile_config.sh
```

## Method 1: CLI Log File

Command-ka ugu muhiimsan:

```bash
./venv/bin/python odoo-bin -c weblearns.conf -d Test --logfile=logs/hospital_odoo.log
```

Casharkan waxaan u sameynay script:

```bash
./start_hospital_logfile.sh
```

Marka script-kan la run gareeyo:

- Odoo wuu bilaabanayaa.
- Logs terminal-ka si badan ugama muuqanayaan.
- Logs waxay ku dhacayaan `logs/hospital_odoo.log`.
- Button-ka `Test Logs` wuxuu logs ku qorayaa isla file-ka.

## Method 2: Watch Log File Live

Terminal labaad fur kadib run garee:

```bash
./watch_hospital_logfile.sh
```

Ama command toos ah:

```bash
tail -f logs/hospital_odoo.log
```

Marka `Hospital > Patients > Test Logs` la click gareeyo, waxaad arki doontaa:

```text
HOSPITAL_LOG_LESSON: Test Logs button clicked
HOSPITAL_LOG_LESSON: selected patient recordset ids=[1]
HOSPITAL_LOG_LESSON: processing patient=cali
HOSPITAL_LOG_LESSON: critical log example only for the lesson
```

## Method 3: Config File Log File

Casharkan waxaan u sameynay config gaar ah:

```text
weblearns-logfile.conf
```

Line-ka muhiimka ah:

```ini
logfile = logs/hospital_odoo_config.log
```

Waxaa kale oo ku jira:

```ini
log_handler = odoo.addons.hospital_management:DEBUG
```

Run garee:

```bash
./start_hospital_logfile_config.sh
```

Kadib terminal kale ku daawo:

```bash
tail -f logs/hospital_odoo_config.log
```

## Common Mistakes

Wrong:

```bash
./venv/bin/python odoo-bin -c weblearns.conf --logfile
```

Correct:

```bash
./venv/bin/python odoo-bin -c weblearns.conf --logfile=logs/hospital_odoo.log
```

Wrong:

```ini
logfile = /root/odoo.log
```

Correct:

```ini
logfile = logs/hospital_odoo.log
```

## Best Practices

- Isticmaal `.log` extension.
- Logs folder gaar ah isticmaal.
- Hubi in folder-ku writable yahay.
- Development-ka CLI method waa fiican yahay.
- Production-ka config file method ayaa fiican.
- Live monitoring u isticmaal `tail -f`.

## Quick Practice

Terminal 1:

```bash
./start_hospital_logfile.sh
```

Terminal 2:

```bash
./watch_hospital_logfile.sh
```

Browser:

```text
http://127.0.0.1:8099/web
```

Odoo dhexdiisa:

```text
Hospital > Patients > open patient > Test Logs
```
