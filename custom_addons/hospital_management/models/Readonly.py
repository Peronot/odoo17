# -*- coding: utf-8 -*-

from odoo import fields, models


class HospitalReadonlyDemo(models.Model):
    _name = "hospital.readonly.demo"
    _description = "Hospital Readonly Attribute Demo"

    name = fields.Char(required=True, default="Weblearns-1-Record")
    amount = fields.Float(default=0.0)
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
