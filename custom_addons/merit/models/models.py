# -*- coding: utf-8 -*-



from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

class MeritCompany(models.Model):
    _name = 'merit.company'
    _description = 'Merit Company'
    _rec_name = 'name'

    name = fields.Char(string='Company Name', required=True)
    code = fields.Char(string='Code')
    contact_person = fields.Char(string='Contact Person')
    phone = fields.Char(string='Phone')
    age = fields.Integer(string="age", required=True)
    email = fields.Char(string='Email')
    website = fields.Char(string='Website')
    address = fields.Text(string='Address')
    notes = fields.Text(string='Notes')
    active = fields.Boolean(default=True)
    status = fields.Selection(
        [
            ('active', 'Active'),
            ('inactive', 'Inactive'),
        ],
        string='Status',
        compute='_compute_status',
        store=True,
    )

    @api.model_create_multi
    def _create(self, vals_list):
        for vals in vals_list:
            age = vals.get('age', 0)
            if age < 18:
                raise ValidationError(
                    "waa in oo kawaynadaa 18"
                )

        return super().create(vals_list)
    @api.depends('active')
    def _compute_status(self):
        for company in self:
            company.status = 'active' if company.active else 'inactive'
