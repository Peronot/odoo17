from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CreateMethodLesson(models.Model):
    _name = 'academy_management.create.lesson'
    _description = 'Odoo Create Method Lesson'

    name = fields.Char(string="School Name")
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    reference = fields.Char(string="Reference", default='New', readonly=True)
    note = fields.Text(string="Lesson Note")

    @api.model_create_multi
    def create(self, vals_list):
        # vals_list waa list ay ku jiraan xogta records-ka cusub ee la abuurayo.
        for vals in vals_list:
            # Haddii name aan la gelin, default ahaan waxaan siinaynaa New School.
            if not vals.get('name'):
                vals['name'] = 'New School'

            # Validation: phone waa qasab ka hor inta record-ka database-ka la gelin.
            if not vals.get('phone'):
                raise ValidationError("Phone number is required.")

            # Haddii reference-ku yahay New, sequence ayaa automatic u sameynaya number cusub.
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = self.env['ir.sequence'].next_by_code(
                    'academy_management.create.lesson'
                ) or 'New'

        # super() wuxuu wacayaa create-kiie-k asalka ahaa ee Odoo si records-ka loo abuuro.
        records = super().create(vals_list)

        # create() waa inuu soo celiyaa recordset-ka cusub.
        return records

    def action_create_example(self):
        # Button-ka form-ka wuxuu abuuraa record tusaale ah si create() override-ka loo tijaabiyo.
        sample_record = self.create({
            'name': 'Create Method Sample',
            'phone': '000000000',
            'email': 'sample@example.com',
            'note': 'This record was created from the create method example button.',
        })

        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Method Example',
            'res_model': self._name,
            'res_id': sample_record.id,
            'view_mode': 'form',
            'target': 'current',
        }
