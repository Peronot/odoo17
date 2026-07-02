from odoo import fields, models
from odoo.exceptions import ValidationError


class WriteMethodLesson(models.Model):
    _name = 'academy_management.write.lesson'
    _description = 'Odoo Write Method Lesson'

    name = fields.Char(string="School Name", required=True)
    amount = fields.Float(string="Amount")
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('updated', 'Updated'),
            ('mass_updated', 'Mass Updated'),
            ('loop_updated', 'Loop Updated'),
        ],
        string="Status",
        default='draft',
    )
    note = fields.Text(string="Lesson Note")

    def write(self, vals):
        # write() waxaa la wacaa marka record horey u jiray la update-gareynayo.
        print("Write method called")
        print("Current recordset:", self)
        print("Changed values:", vals)

        # vals kuma jiraan fields-ka oo dhan; wuxuu hayaa oo keliya fields-ka la beddelay.
        if 'amount' in vals and vals['amount'] < 0:
            raise ValidationError("Amount cannot be negative.")

        # super().write(vals) waa meesha update-ka dhabta ah database-ka lagu sameeyo.
        result = super().write(vals)

        # write() wuxuu return-gareeyaa boolean, badanaa True haddii update-ku guulaysto.
        print("Write result:", result)
        return result

    def action_single_update(self):
        # Button-kan wuxuu update-gareynayaa record-ka hadda form-ka ku furan.
        for record in self:
            record.write({
                'name': 'Single Update',
                'amount': 50,
                'state': 'updated',
            })

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Single Update',
                'message': 'Record-ka hadda furan ayaa lagu update-gareeyay write().',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_mass_update(self):
        # Mass write: records badan ayaa hal mar isku values loogu update-gareynayaa.
        records = self.search([], limit=5)
        records.write({
            'name': 'Mass Editing Name',
            'amount': 1000,
            'state': 'mass_updated',
        })

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Mass Update',
                'message': 'Ilaa 5 records ayaa hal mar lagu update-gareeyay.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_loop_update(self):
        # Loop write: record kasta goonidiis ayaa loo update-gareynayaa.
        records = self.search([], limit=5)
        for record in records:
            record.write({
                'name': 'Loop Update %s' % record.id,
                'amount': 100,
                'state': 'loop_updated',
            })

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Loop Update',
                'message': 'Records-ka waxaa loo update-gareeyay mid mid.',
                'type': 'success',
                'sticky': False,
            },
        }
