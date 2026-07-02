# -*- coding: utf-8 -*-

from html import escape
from pprint import pformat

from odoo import api, fields, models


class OdooMethodFieldsGetSchool(models.Model):
    _name = 'odoo.method.fields.get.school'
    _description = 'Fields Get Method School'

    name = fields.Char(string='School Name', required=True)


class OdooMethodFieldsGetHobby(models.Model):
    _name = 'odoo.method.fields.get.hobby'
    _description = 'Fields Get Method Hobby'

    name = fields.Char(string='Hobby Name', required=True)


class OdooMethodFieldsGetStudent(models.Model):
    _name = 'odoo.method.fields.get.student'
    _description = 'Fields Get Method Student'

    name = fields.Char(string='Student Name', required=True, help='Student full name')
    school_id = fields.Many2one('odoo.method.fields.get.school', string='School')
    hobby_ids = fields.Many2many('odoo.method.fields.get.hobby', string='Hobbies')
    joining_date = fields.Date(string='Joining Date')
    student_fees = fields.Float(string='Student Fees')
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string='Gender',
    )
    active_student = fields.Boolean(string='Active Student', default=True)
    school_data = fields.Json(string='School Data')


class OdooMethodFieldsGetLesson(models.Model):
    _name = 'odoo.method.fields.get.lesson'
    _description = 'How to Use Fields Get Method in Odoo'

    name = fields.Char(
        string='Lesson Title',
        required=True,
        default='How to use fields_get() method in Odoo',
    )
    last_result = fields.Text(string='Last Result', readonly=True)
    output_html = fields.Html(
        string='Output',
        compute='_compute_output_html',
        readonly=True,
        sanitize=False,
    )
    note = fields.Text(string='Lesson Note')

    @api.depends('last_result')
    def _compute_output_html(self):
        for lesson in self:
            output = escape(lesson.last_result or '')
            lesson.output_html = (
                '<div style="width: 100%; display: block;">'
                '<div style="font-size: 22px; margin-bottom: 16px;">Output:</div>'
                '<pre style="'
                'display: block;'
                'width: 100%;'
                'max-width: 100%;'
                'box-sizing: border-box;'
                'background: #f7f7f7;'
                'border: 1px solid #e5e5e5;'
                'border-radius: 24px;'
                'padding: 24px;'
                'white-space: pre-wrap;'
                'overflow-wrap: break-word;'
                'overflow-x: auto;'
                'font-family: monospace;'
                'font-size: 15px;'
                'line-height: 1.6;'
                'color: #111;'
                '">'
                + output +
                '</pre>'
                '</div>'
            )

    def action_get_all_fields(self):
        self.ensure_one()

        fields_info = self.env['odoo.method.fields.get.student'].fields_get()

        self.last_result = (
            'Get All Fields:\n'
            "fields_info = self.env['odoo.method.fields.get.student'].fields_get()\n\n"
            'Return Type: Dictionary\n'
            'Total fields: %s\n'
            'Field names:\n%s'
        ) % (
            len(fields_info),
            self._format_list(sorted(fields_info.keys())),
        )
        return self._show_notification('fields_get()', '%s fields found.' % len(fields_info))

    def action_get_specific_fields(self):
        self.ensure_one()

        fields_info = self.env['odoo.method.fields.get.student'].fields_get(
            ['name', 'school_id', 'joining_date']
        )

        self.last_result = (
            'Get Specific Fields Only:\n'
            "fields_info = self.env['odoo.method.fields.get.student'].fields_get(\n"
            "    ['name', 'school_id', 'joining_date']\n"
            ')\n\n'
            '%s'
        ) % self._format_dict(fields_info)
        return self._show_notification('fields_get()', 'Specific fields metadata shown.')

    def action_get_specific_attributes(self):
        self.ensure_one()

        fields_info = self.env['odoo.method.fields.get.student'].fields_get(
            ['name', 'school_id', 'gender'],
            attributes=['string', 'type', 'required', 'relation', 'selection'],
        )

        self.last_result = (
            'Get Specific Attributes Only:\n'
            "fields_info = self.env['odoo.method.fields.get.student'].fields_get(\n"
            "    ['name', 'school_id', 'gender'],\n"
            "    attributes=['string', 'type', 'required', 'relation', 'selection']\n"
            ')\n\n'
            '%s'
        ) % self._format_dict(fields_info)
        return self._show_notification('fields_get()', 'Specific attributes metadata shown.')

    def action_common_attributes(self):
        self.ensure_one()

        fields_info = self.env['odoo.method.fields.get.student'].fields_get(
            ['name', 'school_id', 'hobby_ids', 'joining_date', 'school_data'],
            attributes=['string', 'type', 'required', 'readonly', 'store', 'relation', 'help'],
        )

        self.last_result = (
            'Common Attributes:\n'
            '- string = field label\n'
            '- type = field type\n'
            '- required = mandatory field\n'
            '- readonly = read only field\n'
            '- store = stored in database\n'
            '- relation = relational model for many2one/many2many\n\n'
            '%s'
        ) % self._format_dict(fields_info)
        return self._show_notification('Common Attributes', 'Common field attributes shown.')

    def action_integration_schema(self):
        self.ensure_one()

        fields_info = self.env['odoo.method.fields.get.student'].fields_get(
            ['name', 'school_id', 'gender', 'joining_date', 'student_fees'],
            attributes=['type'],
        )
        schema = {
            field_name: values.get('type')
            for field_name, values in fields_info.items()
        }

        self.last_result = (
            'Integration Schema Example:\n'
            "schema = self.env['odoo.method.fields.get.student'].fields_get(\n"
            "    ['name', 'school_id', 'gender', 'joining_date', 'student_fees'],\n"
            "    attributes=['type']\n"
            ')\n\n'
            'Schema for third-party systems:\n%s'
        ) % self._format_dict(schema)
        return self._show_notification('Integration Schema', 'Schema metadata shown.')

    def action_compare_fields_get_and_fields(self):
        self.ensure_one()

        student_model = self.env['odoo.method.fields.get.student']
        fields_get_info = student_model.fields_get(
            ['name'],
            attributes=['string', 'type', 'required'],
        )
        fields_object = student_model._fields['name']

        self.last_result = (
            'fields_get() vs _fields:\n\n'
            'fields_get(): returns API-friendly metadata dictionary.\n'
            '_fields: returns Python field objects.\n\n'
            'fields_get() result:\n%s\n\n'
            '_fields result:\n%s'
        ) % (
            self._format_dict(fields_get_info),
            fields_object,
        )
        return self._show_notification('Comparison', 'fields_get() and _fields compared.')

    def action_key_takeaways(self):
        self.ensure_one()

        self.last_result = (
            'Key Takeaways:\n'
            '- fields_get() returns field metadata.\n'
            '- Return type is Dictionary.\n'
            '- It supports field filtering.\n'
            '- It supports attribute filtering.\n'
            '- It is useful for integrations, APIs, schema discovery, and dynamic UI.\n'
            '- It works with all field types.\n\n'
            'Common mistake:\n'
            'fields_get() does not return record data.\n'
            'It returns metadata only.'
        )
        return self._show_notification('Key Takeaways', 'fields_get() key points shown.')

    def _format_dict(self, values):
        return pformat(values, width=100, sort_dicts=False)

    def _format_list(self, values):
        return '[\n    %s\n]' % ',\n    '.join("'%s'" % value for value in values)

    def _show_notification(self, title, message):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': message,
                'type': 'success',
                'sticky': False,
            },
        }
