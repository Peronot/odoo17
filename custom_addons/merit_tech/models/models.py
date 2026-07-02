# -*- coding: utf-8 -*-

from odoo import api, fields, models


class MeritTechStudent(models.Model):
    _name = 'merit.tech.student'
    _description = 'Merit Tech Student'

    name = fields.Char(required=True)
    age = fields.Integer()
    active = fields.Boolean(default=True)
    tag_id = fields.Many2one(
        'merit.tech.create.special.tag',
        string='Tag',
        copy=False,
        readonly=True,
    )

    def init(self):
        super().init()
        self.search([])._sync_student_tags()

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        records._sync_student_tags()
        return records

    def write(self, vals):
        result = super().write(vals)
        if 'name' in vals:
            self._sync_student_tags()
        return result

    def _sync_student_tags(self):
        # Tags lesson: read each student as a tag; if the tag does not exist, register it.
        Tag = self.env['merit.tech.create.special.tag'].sudo()
        for student in self.sudo():
            if not student.name:
                continue

            if student.tag_id:
                student.tag_id.write({
                    'name': student.name,
                })
                continue

            tag = Tag.search([('name', '=', student.name)], limit=1)
            if not tag:
                tag = Tag.create({
                    'name': student.name,
                })
            student.write({
                'tag_id': tag.id,
            })
