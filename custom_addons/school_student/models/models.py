# -*- coding: utf-8 -*-

from odoo import fields, models


class Student(models.Model):
    _inherit = 'wb.student'

    school_ids = fields.Many2many(
        'wb.school',
        relation='wb_school_student_rel',
        column1='student_id',
        column2='school_id',
        string='Schools',
    )
