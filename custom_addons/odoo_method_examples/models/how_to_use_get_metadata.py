# -*- coding: utf-8 -*-

from html import escape
from pprint import pformat

from odoo import api, fields, models


class OdooMethodGetMetadataStudent(models.Model):
    _name = 'odoo.method.get.metadata.student'
    _description = 'Get Metadata Method Student'

    name = fields.Char(string='Student Name', required=True)
    note = fields.Text(string='Note')


class OdooMethodGetMetadataLesson(models.Model):
    _name = 'odoo.method.get.metadata.lesson'
    _description = 'How to Use Get Metadata Method in Odoo'

    name = fields.Char(
        string='Lesson Title',
        required=True,
        default='How to use get_metadata() method in Odoo',
    )
    student_id = fields.Many2one('odoo.method.get.metadata.student', string='Student Record')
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

    def action_create_frontend_record(self):
        self.ensure_one()

        student = self.env['odoo.method.get.metadata.student'].create({
            'name': 'Frontend Student',
            'note': 'This record was created from a button, so xml_id is usually False.',
        })
        self.student_id = student.id
        self.last_result = (
            'Record Created from Frontend/Button:\n'
            'student = self.env[...].create({...})\n\n'
            'Selected student: %s\n'
            'Database ID: %s\n\n'
            'Use Get Metadata button to see xml_id.'
        ) % (student.name, student.id)
        return self._show_notification('Record Created', 'Frontend student record created.')

    def action_get_selected_record_metadata(self):
        self.ensure_one()

        student = self.student_id or self.env.ref(
            'odoo_method_examples.student_metadata_xml_record',
            raise_if_not_found=False,
        )
        if not student:
            self.last_result = 'No student record found. Create a record first.'
            return self._show_notification('No Record', 'Create or select a student record first.')

        metadata = student.get_metadata()
        self.last_result = (
            'Basic Example:\n'
            'metadata = record.get_metadata()\n\n'
            'Return Type: List of Dictionaries\n'
            'Selected record: %s\n\n'
            '%s'
        ) % (student.display_name, self._format(metadata))
        return self._show_notification('get_metadata()', 'Selected record metadata shown.')

    def action_get_xml_record_metadata(self):
        self.ensure_one()

        student = self.env.ref('odoo_method_examples.student_metadata_xml_record')
        metadata = student.get_metadata()
        self.student_id = student.id

        self.last_result = (
            'Record Created from XML/CSV:\n'
            'student = self.env.ref("odoo_method_examples.student_metadata_xml_record")\n'
            'metadata = student.get_metadata()\n\n'
            'This record has an XML ID.\n'
            'In Odoo 17, the metadata key is usually xmlid/xmlids.\n\n'
            '%s'
        ) % self._format(metadata)
        return self._show_notification('XML ID', 'XML record metadata shown.')

    def action_check_xml_id(self):
        self.ensure_one()

        student = self.student_id or self.env.ref('odoo_method_examples.student_metadata_xml_record')
        metadata = student.get_metadata()
        lines = []

        for data in metadata:
            xml_id = data.get('xmlid') or data.get('xml_id')
            if xml_id:
                lines.append('Created from XML/CSV: %s' % xml_id)
            else:
                lines.append('Created from frontend: xmlid is False')

        self.last_result = (
            'Check if Record Has XML ID:\n'
            'metadata = record.get_metadata()\n\n'
            '%s'
        ) % '\n'.join(lines)
        return self._show_notification('XML ID Check', 'XML ID status checked.')

    def action_creator_and_update_info(self):
        self.ensure_one()

        student = self.student_id or self.env.ref('odoo_method_examples.student_metadata_xml_record')
        metadata = student.get_metadata()
        lines = []

        for data in metadata:
            lines.append('Database ID: %s' % data.get('id'))
            lines.append('Created By: %s' % (data.get('create_uid'),))
            lines.append('Created On: %s' % data.get('create_date'))
            lines.append('Last Modified By: %s' % (data.get('write_uid'),))
            lines.append('Last Modified On: %s' % data.get('write_date'))

        self.last_result = (
            'Creator and Update Information:\n'
            'metadata = record.get_metadata()\n\n'
            '%s'
        ) % '\n'.join(lines)
        return self._show_notification('Audit Info', 'Creator and update info shown.')

    def action_loop_through_records(self):
        self.ensure_one()

        students = self.env['odoo.method.get.metadata.student'].search([], limit=5)
        lines = []

        for student in students:
            lines.append('Student: %s' % student.name)
            lines.append(self._format(student.get_metadata()))

        self.last_result = (
            'Loop Through Records:\n'
            "students = self.env['odoo.method.get.metadata.student'].search([])\n"
            'for student in students:\n'
            '    student.get_metadata()\n\n'
            '%s'
        ) % '\n\n'.join(lines)
        return self._show_notification('Loop Records', '%s record(s) checked.' % len(students))

    def action_compare_get_metadata_and_fields_get(self):
        self.ensure_one()

        student = self.student_id or self.env.ref('odoo_method_examples.student_metadata_xml_record')
        metadata = student.get_metadata()
        fields_info = self.env['odoo.method.get.metadata.student'].fields_get(
            ['name'],
            attributes=['string', 'type', 'required'],
        )

        self.last_result = (
            'get_metadata() vs fields_get()\n\n'
            'fields_get() = Field metadata / model structure.\n'
            'get_metadata() = Record metadata / record technical info.\n\n'
            'get_metadata() result:\n%s\n\n'
            'fields_get() result:\n%s'
        ) % (
            self._format(metadata),
            self._format(fields_info),
        )
        return self._show_notification('Comparison', 'get_metadata() and fields_get() compared.')

    def action_key_takeaways(self):
        self.ensure_one()

        self.last_result = (
            'Key Takeaways:\n'
            '- get_metadata() returns record technical information.\n'
            '- Return type is List of Dictionaries.\n'
            '- It shows Database ID, Created By, Created Date, Last Modified By, Last Modified Date.\n'
            '- It can show XML ID, XML IDs, and noupdate status.\n'
            '- In Odoo 17, XML ID keys are usually xmlid and xmlids.\n'
            '- XML ID means module_name.record_id.\n'
            '- Frontend-created records usually have no XML ID.\n'
            '- get_metadata() takes no parameter.\n\n'
            'Difference:\n'
            'fields_get() = Field metadata\n'
            'get_metadata() = Record metadata'
        )
        return self._show_notification('Key Takeaways', 'get_metadata() key points shown.')

    def _format(self, value):
        return pformat(value, width=100, sort_dicts=False)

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
