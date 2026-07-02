# -*- coding: utf-8 -*-

from odoo import fields, models


class HospitalInvisibleDemo(models.Model):
    _name = "hospital.invisible.demo"
    _description = "Hospital Invisible Attribute Demo"

    name = fields.Char(
        string="Name",
        default="Weblearns-1-Record",
        required=True,
    )
    amount = fields.Float(
        string="Amount",
        default=0.0,
    )
    ref = fields.Selection(
        [
            ("school", "School"),
            ("student", "Student"),
            ("hobby", "Hobby"),
            ("sale", "Sale"),
            ("invoice", "Invoice"),
            ("purchase", "Purchase"),
        ],
        string="Ref Field",
    )
