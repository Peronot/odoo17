from odoo import fields, models
from odoo.exceptions import UserError


class EnsureOneLesson(models.Model):
    _name = 'odoo.orm.ensure.one.lesson'
    _description = 'Odoo Ensure One Method Lesson'

    name = fields.Char(string="School Name", required=True)
    amount = fields.Float(string="Amount")
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string="Status",
        default='draft',
    )
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample records ayaa loo abuurayaa si single iyo multiple record examples loo tijaabiyo.
        records = self.create([
            {
                'name': 'ABC School',
                'amount': 100,
                'state': 'draft',
            },
            {
                'name': 'Web Academy',
                'amount': 250,
                'state': 'draft',
            },
            {
                'name': 'Odoo Institute',
                'amount': 500,
                'state': 'draft',
            },
        ])

        self.last_result = "Sample records created: %s" % records
        return self._show_notification('Samples Created', '%s sample records created.' % len(records))

    def action_print_single_name(self):
        # ensure_one() wuxuu xaqiijinayaa in self uu yahay hal record oo keliya.
        self.ensure_one()

        self.last_result = "Single record confirmed by ensure_one(): %s\nName: %s" % (
            self,
            self.name,
        )
        return self._show_notification('Single Record', 'ensure_one() passed for this record.')

    def action_confirm_single(self):
        # Method-kan waxaa loogu talagalay hal record oo keliya, sida form button.
        self.ensure_one()

        self.state = 'confirmed'
        self.last_result = "Record %s was confirmed after ensure_one()." % self
        return self._show_notification('Confirmed', 'One record was confirmed.')

    def action_done_single(self):
        # Single operation: haddii multiple records la doorto, ensure_one() ValueError ayuu keeni lahaa.
        self.ensure_one()

        self.state = 'done'
        self.last_result = "Record %s was moved to Done after ensure_one()." % self
        return self._show_notification('Done', 'One record was moved to Done.')

    def action_confirm_all_with_loop(self):
        # Haddii records badan la processing-gareynayo, loop ayaa sax ah halkii self.ensure_one() toos looga wici lahaa.
        processed_names = []
        for record in self:
            record.ensure_one()
            record.state = 'confirmed'
            processed_names.append(record.name)

        message = "Processed records one by one using loop: %s" % processed_names
        self.write({'last_result': message})
        return self._show_notification('Loop Processing', '%s record(s) confirmed safely.' % len(self))

    def action_show_multiple_error(self):
        # Example-kan wuxuu si ula kac ah u abuurayaa multiple recordset kadibna ensure_one() ayuu tijaabinayaa.
        records = self.search([], limit=2)

        try:
            records.ensure_one()
        except ValueError as error:
            self.last_result = (
                "Multiple recordset: %s\n"
                "ensure_one() error: %s\n"
                "Reason: ensure_one() wuxuu rabaa exactly one record."
                % (records, error)
            )
            raise UserError("Expected singleton example: %s" % error)

        self.last_result = "No error. Only one record was found: %s" % records
        return self._show_notification('No Error', 'Only one record was found.')

    def action_show_empty_error(self):
        # Empty recordset example: search domain-kan wuxuu soo celinayaa recordset madhan.
        empty_recordset = self.search([('id', '=', 0)])

        try:
            empty_recordset.ensure_one()
        except ValueError as error:
            self.last_result = (
                "Empty recordset: %s\n"
                "ensure_one() error: %s\n"
                "Reason: recordset madhan ma aha hal record."
                % (empty_recordset, error)
            )
            raise UserError("Empty recordset example: %s" % error)

        self.last_result = "No error. Unexpected recordset: %s" % empty_recordset
        return self._show_notification('No Error', 'Unexpected record was found.')

    def action_compare_ensure_one_and_loop(self):
        # Summary example: ensure_one() waa single record, loop-na waa multiple records.
        records = self.search([], limit=3)
        self.last_result = (
            "ensure_one(): use when method needs exactly one record.\n"
            "Loop: use when processing multiple records.\n"
            "Example recordset for loop: %s\n"
            "Names from loop: %s"
            % (records, records.mapped('name'))
        )
        return self._show_notification('ensure_one() vs Loop', 'Comparison was written in Last Result.')

    def _show_notification(self, title, message):
        # Helper method: buttons-ka oo dhan waxay isticmaalaan notification isku style ah.
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': message,
                'type': 'success',
                'sticky': False,
            },
        }
