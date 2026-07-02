from odoo import fields, models
from odoo.exceptions import UserError


class UnlinkMethodLesson(models.Model):
    _name = 'academy_management.unlink.lesson'
    _description = 'Odoo Unlink Method Lesson'

    name = fields.Char(string="School Name", required=True)
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string="Status",
        default='draft',
    )
    note = fields.Text(string="Lesson Note")

    def action_confirm(self):
        # Button-kan wuxuu record-ka ka dhigayaa confirmed si delete validation-ka loo tijaabiyo.
        for record in self:
            record.state = 'confirmed'

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Confirmed',
                'message': 'Record-ka confirmed ayaa laga dhigay. Hadda lama delete-gareyn karo.',
                'type': 'warning',
                'sticky': False,
            },
        }

    def action_done(self):
        # Button-kan wuxuu record-ka ka dhigayaa done; unlink() wuxuu ka hortagayaa delete-ka done records.
        for record in self:
            record.state = 'done'

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Done',
                'message': 'Record-ka Done ayaa laga dhigay. Hadda lama delete-gareyn karo.',
                'type': 'warning',
                'sticky': False,
            },
        }

    def action_reset_to_draft(self):
        # Draft state wuxuu oggolaanayaa in record-ka la delete-gareeyo.
        for record in self:
            record.state = 'draft'

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Draft',
                'message': 'Record-ka Draft ayaa lagu celiyay. Hadda waa la delete-gareyn karaa.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_delete_current_record(self):
        # Custom delete button: current record-ka ayuu unlink() ku delete-gareynayaa.
        self.ensure_one()
        self.unlink()

        # Record-ka waa la tiray, sidaas darteed waxaan user-ka ku celinaynaa list view-ga.
        return {
            'type': 'ir.actions.act_window',
            'name': 'Unlink Method',
            'res_model': self._name,
            'view_mode': 'tree,form',
            'target': 'current',
        }

    def action_delete_draft_records(self):
        # Search and delete: wuxuu raadinayaa draft records, kadib unlink() ayuu ku tirtirayaa.
        draft_records = self.search([('state', '=', 'draft')], limit=5)

        # exists() wuxuu hubinayaa in records-ku weli database-ka ku jiraan ka hor delete.
        draft_records = draft_records.exists()
        deleted_count = len(draft_records)

        if draft_records:
            draft_records.unlink()

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Draft Records Deleted',
                'message': '%s draft record(s) ayaa la delete-gareeyay.' % deleted_count,
                'type': 'success',
                'sticky': False,
            },
        }

    def unlink(self):
        # unlink() waxaa la wacaa marka records laga delete-gareynayo database-ka.
        print("Unlink method called")
        print("Records to delete:", self)

        # self waa recordset-ka la delete-gareynayo; wuxuu noqon karaa hal record ama records badan.
        for record in self:
            if record.state in ('confirmed', 'done'):
                raise UserError(
                    "You cannot delete confirmed or done records. Reset to Draft first."
                )

        # super().unlink() waa meesha delete-ka dhabta ah database-ka ka dhacayo.
        result = super().unlink()

        # unlink() wuxuu return-gareeyaa boolean, badanaa True haddii delete-ku guulaysto.
        print("Unlink result:", result)
        return result
