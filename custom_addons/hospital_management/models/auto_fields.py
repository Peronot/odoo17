# -*- coding: utf-8 -*-

from odoo import api, fields, models


class HospitalAutoFieldDemo(models.Model):
    _name = "hospital.auto.field.demo"
    _description = "Hospital Auto Created Fields Demo"

    name = fields.Char(default="Auto Fields Demo", required=True)
    update_counter = fields.Integer(default=0, readonly=True)
    virtual_summary = fields.Char(compute="_compute_virtual_summary")
    stored_summary = fields.Char(compute="_compute_stored_summary", store=True)

    @api.depends("name", "update_counter")
    def _compute_virtual_summary(self):
        for record in self:
            record.virtual_summary = "%s / updates: %s" % (record.name, record.update_counter)

    @api.depends("name", "update_counter")
    def _compute_stored_summary(self):
        for record in self:
            record.stored_summary = "%s / updates: %s" % (record.name, record.update_counter)

    def action_update_write_fields(self):
        for record in self:
            record.update_counter += 1

        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": "Auto Fields",
                "message": "write_uid and write_date were updated. Reload the form to compare values.",
                "type": "success",
                "sticky": False,
            },
        }
