from pprint import pformat

from lxml import etree

from odoo import api, fields, models


class GetViewLesson(models.Model):
    _name = 'odoo.orm.get.view.lesson'
    _description = 'Odoo Get View Method Lesson'

    name = fields.Char(string="Name", required=True)
    amount = fields.Float(string="Amount")
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    dynamic_student_id = fields.Many2one(
        'odoo.orm.name.search.student',
        string="Dynamic Student",
        help="This field is added to the form view dynamically from get_view().",
    )
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        # get_view() waxaa Odoo wacaa marka view la furayo: form, tree, search, iwm.
        res = super().get_view(view_id=view_id, view_type=view_type, **options)

        # res['arch'] waa XML string-ka view-ga. Waxaan u beddelaynaa XML object si aan u modify-gareyno.
        doc = etree.fromstring(res['arch'])

        if view_type == 'form':
            # Form view: field-ka name label-kiisa ayaan si dynamic ah u beddelaynaa.
            name_fields = doc.xpath("//field[@name='name']")
            if name_fields:
                name_fields[0].set('string', 'School Name From get_view()')

            # Form view: amount field required ayaan ka dhigaynaa.
            amount_fields = doc.xpath("//field[@name='amount']")
            if amount_fields:
                amount_fields[0].set('required', '1')

                # Context-based UI: haddii context-ku leeyahay hide_amount_from_get_view, amount waa la qarinayaa.
                if self.env.context.get('hide_amount_from_get_view'):
                    amount_fields[0].set('invisible', '1')

            # Add new field dynamically: dynamic_student_id ayaan ka dib name ku daraynaa haddii uusan hore arch-ka ugu jirin.
            dynamic_fields = doc.xpath("//field[@name='dynamic_student_id']")
            if name_fields and not dynamic_fields:
                new_field = etree.Element('field', name='dynamic_student_id')
                name_fields[0].addnext(new_field)

        elif view_type in ('tree', 'list'):
            # Tree/List view: amount label ayaan beddelaynaa si tree view modification loo arko.
            amount_fields = doc.xpath("//field[@name='amount']")
            if amount_fields:
                amount_fields[0].set('string', 'Amount From get_view()')

        elif view_type == 'search':
            # Search view: search tag-ga ayaan ku daraynaa filter dynamic ah.
            search_nodes = doc.xpath('//search')
            existing_filter = doc.xpath("//filter[@name='get_view_amount_filter']")
            if search_nodes and not existing_filter:
                new_filter = etree.Element(
                    'filter',
                    name='get_view_amount_filter',
                    string='Amount > 100',
                    domain="[('amount', '>', 100)]",
                )
                search_nodes[0].append(new_filter)

        # XML object-ka waxaan dib ugu celinaynaa string, kadib res ayaan return-gareynaa.
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res

    def action_show_get_view_result(self):
        # Button-kan wuxuu si programmatic ah u wacayaa get_view() si arch result-ka loo arko.
        self.ensure_one()

        result = self.get_view(view_type='form')
        self.last_result = pformat({
            'return_type': type(result).__name__,
            'result_keys': list(result.keys()),
            'arch_contains_dynamic_student_id': 'dynamic_student_id' in result.get('arch', ''),
            'arch_preview': result.get('arch', '')[:1000],
        })
        return self._show_notification('get_view() Result', 'Form view architecture was generated dynamically.')

    def action_open_hidden_amount_view(self):
        # Action-kan wuxuu isla form-ka ku furayaa context gaar ah, get_view()-kuna amount field wuu qarinayaa.
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Get View Hidden Amount',
            'res_model': self._name,
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
            'context': dict(self.env.context, hide_amount_from_get_view=True),
        }

    def action_open_normal_view(self):
        # Action-kan wuxuu form-ka caadi u furayaa context la'aan, amount field-kuna wuu muuqanayaa.
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Get View Normal',
            'res_model': self._name,
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
            'context': dict(self.env.context, hide_amount_from_get_view=False),
        }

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
