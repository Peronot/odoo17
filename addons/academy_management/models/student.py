from geoip2 import records

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Student(models.Model):
    _name = 'academy_management.student'
    _description = 'Academy Management Student'

    name = fields.Char(string="Student Name", required=True)
    phone = fields.Char(string="Phone Number")
    age = fields.Integer(string="age", required=True)
    email = fields.Char(string="Email Address")
    reference = fields.Char(string="Reference", default='New', readonly=True)

    # @api.model_create_multi
    # def create(self, vals_list):
    #     for vals in vals_list:
    #         if not vals.get('phone'):
    #             raise ValidationError("Phone number is required")
    #
    #         if vals.get('reference', 'New') == 'New':
    #             vals['reference'] = self.env['ir.sequence'].next_by_code(
    #                 'academy_management.student'
    #             ) or 'New'
    #
    #     records = super().create(vals_list)
    #     return records

    @api.model_create_multi
    def _create(self, vals_list):
        for vals in vals_list:
            age = vals.get('age', 0)
            if age < 18:
                raise ValidationError("waa in oo kawaynadaa 18")
        records = super().create(vals_list)
        return records
