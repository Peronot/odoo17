# -*- coding: utf-8 -*-

from odoo import fields, models


class JamhuriyoRecord(models.Model):
    _name = "jamhuriyo.record"
    _description = "Jamhuriyo Record"
    _order = "id desc"

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")
    number = fields.Char(string="Number")
    is_default_demo = fields.Boolean(string="Default Demo")
    joining_date = fields.Date(string="Joining Date")
    meeting_datetime = fields.Datetime(string="Meeting Datetime")
    follow_up_date = fields.Date(string="Follow Up Date")
    image_1920 = fields.Image(string="Image")
    country_id = fields.Many2one("res.country", string="Country")
    title_id = fields.Many2one("res.partner.title", string="Title")
    category_ids = fields.Many2many("res.partner.category", string="Tags")
    line_ids = fields.One2many("jamhuriyo.record.line", "record_id", string="Lines")
    binary_file = fields.Binary(string="Upload File")
    file_name = fields.Char(string="File Name")


class JamhuriyoRecordLine(models.Model):
    _name = "jamhuriyo.record.line"
    _description = "Jamhuriyo Record Line"

    name = fields.Char(string="Description", required=True)
    amount = fields.Float(string="Amount")
    record_id = fields.Many2one("jamhuriyo.record", string="Jamhuriyo Record", required=True, ondelete="cascade")
