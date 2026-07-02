# -*- coding: utf-8 -*-

import logging

from odoo import fields, models

_logger = logging.getLogger(__name__)


class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _description = "Hospital Patient"

    name = fields.Char(required=True)
    age = fields.Integer()
    phone = fields.Char()
    notes = fields.Text()

    def action_test_custom_logs(self):
        _logger.info("HOSPITAL_LOG_LESSON: Test Logs button clicked")
        _logger.debug("HOSPITAL_LOG_LESSON: selected patient recordset ids=%s", self.ids)

        if not self:
            _logger.warning("HOSPITAL_LOG_LESSON: button called without patient records")
            return True

        for patient in self:
            _logger.info("HOSPITAL_LOG_LESSON: processing patient=%s", patient.name)

            if not patient.phone:
                _logger.warning("HOSPITAL_LOG_LESSON: patient %s does not have a phone number", patient.name)

            if patient.age and patient.age < 0:
                _logger.error("HOSPITAL_LOG_LESSON: patient %s has invalid age=%s", patient.name, patient.age)

        _logger.critical("HOSPITAL_LOG_LESSON: critical log example only for the lesson")
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": "Custom Logs",
                "message": "Logs were written in the Odoo terminal.",
                "type": "success",
                "sticky": False,
            },
        }
