from pprint import pformat

from odoo import api, fields, models


class DefaultGetLesson(models.Model):
    _name = 'odoo.orm.default.get.lesson'
    _description = 'Odoo Default Get Method Lesson'

    name = fields.Char(string="School Name")
    amount = fields.Float(string="Amount", default=0.0)
    joining_date = fields.Date(string="Joining Date")
    currency_id = fields.Many2one('res.currency', string="Currency")
    user_id = fields.Many2one('res.users', string="Responsible User")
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

    @api.model
    def default_get(self, fields_list):
        # default_get() waxaa Odoo wacaa marka user-ku furayo form cusub.
        print("Default Get Method Called")
        print("Fields List:", fields_list)

        # Mar walba super() wac si field defaults iyo context defaults hore loo ilaaliyo.
        res = super().default_get(fields_list)

        # Static/dynamic default: haddii name field la rabo, default name ayaan gelinaynaa.
        if 'name' in fields_list:
            res['name'] = self.env.context.get('default_name') or 'Sunny School'

        # Field default amount=0.0 waa la override-gareyn karaa default_get() dhexdiisa.
        if 'amount' in fields_list:
            res['amount'] = self.env.context.get('default_amount', 20000)

        # Date default: maanta ayaa si dynamic ah loo gelinayaa.
        if 'joining_date' in fields_list:
            res['joining_date'] = fields.Date.today()

        # Current user default: user-ka hadda login gareysan ayaa Many2one ahaan loo set-gareynayaa.
        if 'user_id' in fields_list:
            res['user_id'] = self.env.user.id

        # Selection default: draft ayuu ku bilaabanayaa.
        if 'state' in fields_list:
            res['state'] = self.env.context.get('default_state') or 'draft'

        # Many2one default waa inuu noqdaa existing record ID, ma aha random ID.
        if 'currency_id' in fields_list:
            currency = self.env['res.currency'].search([('name', '=', 'USD')], limit=1)
            if currency:
                res['currency_id'] = currency.id
            elif self.env.company.currency_id:
                res['currency_id'] = self.env.company.currency_id.id

        print("Default Get Return Value:", res)
        return res

    def action_show_current_defaults(self):
        # Button-kan wuxuu si programmatic ah u wacayaa default_get() si output-ka loo arko.
        fields_list = [
            'name',
            'amount',
            'joining_date',
            'currency_id',
            'user_id',
            'state',
        ]
        defaults = self.default_get(fields_list)

        self.last_result = pformat({
            'fields_list': fields_list,
            'default_get_return_dictionary': defaults,
        })
        return self._show_notification('Default Values', 'default_get() return dictionary was shown.')

    def action_open_context_default_form(self):
        # Action-kan wuxuu form cusub ku furayaa context defaults si default_get() u akhriyo.
        return {
            'type': 'ir.actions.act_window',
            'name': 'Default Get With Context',
            'res_model': self._name,
            'view_mode': 'form',
            'target': 'current',
            'context': {
                'default_name': 'Context School',
                'default_amount': 5000,
                'default_state': 'confirmed',
            },
        }

    def action_compare_field_default_and_default_get(self):
        # Field default amount=0.0, laakiin default_get() wuxuu ka dhigayaa 20000 ama context amount.
        defaults = self.default_get(['amount', 'state'])
        self.last_result = pformat({
            'field_default_amount': 'amount = fields.Float(default=0.0)',
            'default_get_override': defaults,
        })
        return self._show_notification('Field Default vs default_get', 'Default comparison was shown.')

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
