# -*- coding: utf-8 -*-

from odoo import fields, models


class School(models.Model):
    _name = 'wb.school'
    _description = 'School'

    name = fields.Char(string='School Name', required=True)
    image = fields.Image(string='School Image')
    code = fields.Char(string='Code')
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.company.currency_id,
        help='Please select the currency.',
    )
    amount = fields.Monetary(
        string='School Fees',
        currency_field='currency_id',
        help='Enter the school fee amount.',
    )
    upload_file = fields.Binary(string='Upload File', copy=False)
    upload_file_name = fields.Char(string='File Name')
    multi_file_ids = fields.Many2many('ir.attachment', string='Multi Files Upload')
    reference_doc = fields.Reference(
        selection=[
            ('sale.order', 'Sale Order'),
            ('account.move', 'Invoice'),
            ('res.partner', 'Customer'),
            ('wb.student', 'Student'),
        ],
        string='Reference Document',
        help='Select related document.',
    )
    student_ids = fields.Many2many(
        'wb.student',
        relation='wb_school_student_rel',
        column1='school_id',
        column2='student_id',
        string='Students',
    )
