from odoo import fields, models
from odoo.exceptions import UserError


class ExistsMethodLesson(models.Model):
    _name = 'academy_management.exists.lesson'
    _description = 'Odoo Exists Method Lesson'

    name = fields.Char(string="Lesson Name", required=True)
    target_record_id = fields.Integer(string="Target Record ID")
    target_record_ids = fields.Char(
        string="Target Record IDs",
        default="1, 2, 9999",
        help="Write IDs separated by comma, for example: 1, 2, 9999",
    )
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def _parse_target_ids(self):
        # Helper method: text-ka IDs-ka ah wuxuu u beddelayaa list of integers.
        self.ensure_one()

        ids = []
        for value in (self.target_record_ids or '').split(','):
            value = value.strip()
            if not value:
                continue
            if not value.isdigit():
                raise UserError("Target Record IDs must contain numbers only.")
            ids.append(int(value))

        if not ids:
            raise UserError("Please enter at least one target record ID.")

        return ids

    def action_check_target_record(self):
        # browse() wuxuu ID u beddelaa recordset, laakiin ma caddeeyo in record-ku database-ka ku jiro.
        self.ensure_one()

        if not self.target_record_id:
            raise UserError("Please enter a Target Record ID first.")

        record = self.browse(self.target_record_id)
        existing_record = record.exists()

        # exists() wuxuu soo celiyaa recordset-ka kaliya ee dhab ahaan database-ka ku jira.
        if not existing_record:
            raise UserError("Record ID %s is not available in database." % self.target_record_id)

        self.last_result = "Record exists: %s" % existing_record

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Record Exists',
                'message': 'Record ID %s database-ka wuu ku jiraa.' % self.target_record_id,
                'type': 'success',
                'sticky': False,
            },
        }

    def action_safe_delete_target_record(self):
        # Safe delete: marka hore exists() ayaa la isticmaalayaa, kadib unlink() ayaa la wacayaa.
        self.ensure_one()

        if not self.target_record_id:
            raise UserError("Please enter a Target Record ID first.")

        record = self.browse(self.target_record_id)
        existing_record = record.exists()

        if not existing_record:
            raise UserError("Cannot delete. Record ID %s does not exist." % self.target_record_id)

        existing_record.unlink()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Exists Method',
            'res_model': self._name,
            'view_mode': 'tree,form',
            'target': 'current',
        }

    def action_filter_existing_records(self):
        # Records badan: exists() wuxuu ka saaraya IDs-ka aan database-ka ku jirin.
        self.ensure_one()

        target_ids = self._parse_target_ids()
        records = self.browse(target_ids)
        existing_records = records.exists()

        if not existing_records:
            raise UserError("No valid records found.")

        missing_count = len(records) - len(existing_records)
        self.last_result = (
            "Requested IDs: %s\nExisting records: %s\nMissing records count: %s"
            % (target_ids, existing_records, missing_count)
        )

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Existing Records Filtered',
                'message': '%s valid record(s) found. %s missing record(s) ignored.' % (
                    len(existing_records),
                    missing_count,
                ),
                'type': 'success',
                'sticky': False,
            },
        }

    def action_strict_check_records(self):
        # Strict pattern: dhammaan IDs-ka waa inay jiraan; haddii mid maqan yahay, UserError ayaa la tuurayaa.
        self.ensure_one()

        target_ids = self._parse_target_ids()
        records = self.browse(target_ids)
        existing_records = records.exists()

        if len(existing_records) != len(records):
            raise UserError("Some records are not available. Strict check failed.")

        self.last_result = "All requested records exist: %s" % existing_records

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Strict Check Passed',
                'message': 'Dhammaan target records database-ka way ku jiraan.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_create_sample_record(self):
        # Sample record ayuu abuurayaa si aad ID jira ugu tijaabiso exists().
        self.ensure_one()

        sample_record = self.create({
            'name': '%s Sample' % self.name,
            'target_record_ids': self.target_record_ids,
            'note': 'This record was created for exists() testing.',
        })

        self.target_record_id = sample_record.id
        self.last_result = "Sample record created: %s" % sample_record

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Sample Created',
                'message': 'Sample record ID %s ayaa la abuuray.' % sample_record.id,
                'type': 'success',
                'sticky': False,
            },
        }
