# -*- coding: utf-8 -*-

from odoo import fields, models, api


class TestTest(models.Model):
    _name = 'test.test'
    _description = 'Test'

    name = fields.Char(string='Name', required=True)
    age = fields.Integer(string='Age')

   