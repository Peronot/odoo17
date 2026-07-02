# How to Add Custom Logs in Odoo 17

Casharkan wuxuu ku jiraa module-ka `hospital_management`.

## Step 1: Import Logging

File:

`custom_addons/hospital_management/models/models.py`

Code:

```python
import logging
```

## Step 2: Create Logger Object

```python
_logger = logging.getLogger(__name__)
```

`__name__` wuxuu logs-ka ku tusayaa Python module path-ka saxda ah.

## Step 3: Add Button Method

Model-ka `hospital.patient` wuxuu leeyahay method-kan:

```python
def action_test_custom_logs(self):
    _logger.info("Hospital custom log button clicked")
```

Button-ku wuxuu ku jiraa:

`custom_addons/hospital_management/views/views.xml`

```xml
<button name="action_test_custom_logs"
        string="Test Logs"
        type="object"
        class="btn-primary"/>
```

## Step 4: Test From Odoo UI

1. Restart Odoo server.
2. Upgrade module-ka:

```bash
python odoo-bin -c weblance.config -u hospital_management
```

3. Fur Odoo.
4. Tag `Hospital > Patients`.
5. Samee patient cusub.
6. Fur patient form.
7. Click `Test Logs`.

## Step 5: See Logs In Terminal

Haddii Odoo terminal laga run gareeyay:

```bash
python odoo-bin -c weblance.config
```

logs-ka terminal ayay ka muuqanayaan.

## Step 6: See Logs In File

Haddii aad rabto log file:

```bash
python odoo-bin -c weblance.config --logfile=odoo.log
```

Kadib logs-ka waxay geli doonaan `odoo.log`.

## Log Levels Used In This Module

```python
_logger.info("Hospital custom log button clicked")
_logger.debug("Debug log: selected patient recordset ids=%s", self.ids)
_logger.warning("Patient %s does not have a phone number", patient.name)
_logger.error("Patient %s has invalid age: %s", patient.name, patient.age)
_logger.critical("Critical log example only for the logging lesson")
```

## Why Debug May Not Appear

`DEBUG` logs mar walba ma muuqdaan. Si aad u aragto logs-ka module-kan adigoon Odoo oo dhan debug ka dhigin, run garee:

```bash
./venv/bin/python odoo-bin -c weblearns.conf -d Test --log-handler=odoo.addons.hospital_management:DEBUG
```

Haddii aad rabto Odoo oo dhan debug, markaas isticmaal:

```bash
./venv/bin/python odoo-bin -c weblearns.conf -d Test --log-level=debug --log-handler=odoo.addons.hospital_management:DEBUG
```

## print() vs Logger

Ha isticmaalin:

```python
print("Button clicked")
```

Isticmaal:

```python
_logger.info("Button clicked")
```

Logger-ku wuxuu leeyahay timestamp, log level, logger name, terminal output, iyo log file support.
