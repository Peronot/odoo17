from odoo import api, fields, models


class CopyMethodLesson(models.Model):
    _name = 'academy_management.copy.lesson'
    _description = 'Odoo Copy Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    school_name = fields.Char(string="School Name")
    joining_date = fields.Date(
        string="Joining Date",
        copy=False,
        default=fields.Date.today,
    )
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    note = fields.Text(string="Note", copy=False)
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string="Status",
        default='draft',
        copy=False,
    )
    duplicated_from_id = fields.Many2one(
        'academy_management.copy.lesson',
        string="Duplicated From",
        readonly=True,
        copy=False,
    )

    def action_confirm(self):
        # Button-kan wuxuu state-ka ka dhigayaa confirmed si copy() uu u tuso state reset.
        for record in self:
            record.state = 'confirmed'

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Confirmed',
                'message': 'Record-ka waa la confirmed gareeyay.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_done(self):
        # Button-kan wuxuu state-ka ka dhigayaa done; duplicate record-ku haddana draft ayuu ku bilaabanayaa.
        for record in self:
            record.state = 'done'

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Done',
                'message': 'Record-ka waxaa loo beddelay Done.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_duplicate_record(self):
        # Custom button method: current record-ka ayuu copy() ku duplicate-gareynayaa.
        self.ensure_one()

        duplicate_record = self.copy(default={
            'name': '%s (Button Copy)' % self.name,
            'duplicated_from_id': self.id,
        })

        print("Original Record:", self)
        print("Duplicated Record:", duplicate_record)

        return {
            'type': 'ir.actions.act_window',
            'name': 'Duplicated Copy Method Record',
            'res_model': self._name,
            'res_id': duplicate_record.id,
            'view_mode': 'form',
            'target': 'current',
        }

    @api.returns('self', lambda value: value.id)
    def copy(self, default=None):
        # copy() waxaa la wacaa marka record jira laga sameynayo duplicate record cusub.
        self.ensure_one()

        # default=None waa safe pattern; waxaan u beddelaynaa dictionary si aan values ugu darno.
        default = dict(default or {})

        # setdefault wuxuu value gelinayaa kaliya haddii key-ga uusan default hore ugu jirin.
        default.setdefault('name', '%s (Copy)' % self.name)
        default.setdefault('state', 'draft')
        default.setdefault('duplicated_from_id', self.id)

        print("Copy method called")
        print("Current Record:", self)
        print("Default Values:", default)

        # super().copy(default=default) ayaa abuuraya record-ka duplicate-ka ah.
        new_record = super().copy(default=default)

        # copy() wuxuu return-gareeyaa new recordset-ka la duplicate-gareeyay.
        print("New Record:", new_record)
        return new_record
