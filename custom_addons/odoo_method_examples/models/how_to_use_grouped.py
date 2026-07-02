# -*- coding: utf-8 -*-

from html import escape

from odoo import api, fields, models


class OdooMethodGroupedSchool(models.Model):
    _name = 'odoo.method.grouped.school'
    _description = 'Grouped Method School'

    name = fields.Char(string='School Name', required=True)
    code = fields.Char(string='Code')


class OdooMethodGroupedStudent(models.Model):
    _name = 'odoo.method.grouped.student'
    _description = 'Grouped Method Student'
    _order = 'name'

    name = fields.Char(string='Student Name', required=True)
    school_id = fields.Many2one('odoo.method.grouped.school', string='School')
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string='Gender',
    )
    fee = fields.Float(string='Fee')


class OdooMethodGroupedLesson(models.Model):
    _name = 'odoo.method.grouped.lesson'
    _description = 'How to Use Grouped Method in Odoo'

    name = fields.Char(
        string='Lesson Title',
        required=True,
        default='How to use grouped() method in Odoo',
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

    def action_create_sample_records(self):
        self.ensure_one()

        school_model = self.env['odoo.method.grouped.school']
        student_model = self.env['odoo.method.grouped.student']

        school_a = school_model.create({
            'name': 'School A',
            'code': 'A',
        })
        school_b = school_model.create({
            'name': 'School B',
            'code': 'B',
        })
        school_c = school_model.create({
            'name': 'School C',
            'code': 'C',
        })

        students = student_model.create([
            {
                'name': 'Ahmed Ali',
                'school_id': school_a.id,
                'gender': 'male',
                'fee': 100,
            },
            {
                'name': 'Asha Mohamed',
                'school_id': school_a.id,
                'gender': 'female',
                'fee': 150,
            },
            {
                'name': 'Yusuf Hassan',
                'school_id': school_b.id,
                'gender': 'male',
                'fee': 120,
            },
            {
                'name': 'Hodan Omar',
                'school_id': school_c.id,
                'gender': 'female',
                'fee': 200,
            },
            {
                'name': 'Student Without Gender',
                'school_id': school_c.id,
                'fee': 90,
            },
        ])

        self.last_result = (
            'Sample records created.\n'
            'Schools: %s\n'
            'Students: %s'
        ) % ((school_a | school_b | school_c).mapped('name'), students.mapped('name'))
        return self._show_notification('Samples Created', '%s student records created.' % len(students))

    def action_group_by_school(self):
        self.ensure_one()

        students = self.env['odoo.method.grouped.student'].search([])
        student_groups = students.grouped('school_id')

        self.last_result = (
            "Group Students by School:\n"
            "student_groups = students.grouped('school_id')\n\n"
            "%s"
        ) % self._format_school_groups(student_groups)
        return self._show_notification('grouped()', '%s school group(s) created.' % len(student_groups))

    def action_group_by_gender(self):
        self.ensure_one()

        students = self.env['odoo.method.grouped.student'].search([])
        gender_groups = students.grouped('gender')

        self.last_result = (
            "Group Students by Gender:\n"
            "gender_groups = students.grouped('gender')\n\n"
            "%s"
        ) % self._format_value_groups(gender_groups)
        return self._show_notification('grouped()', '%s gender group(s) created.' % len(gender_groups))

    def action_understand_false_group(self):
        self.ensure_one()

        students = self.env['odoo.method.grouped.student'].search([])
        gender_groups = students.grouped('gender')
        false_group = gender_groups.get(False, self.env['odoo.method.grouped.student'])

        self.last_result = (
            'Understanding False Group:\n'
            "False means the grouped field has no value.\n\n"
            'Students without gender: %s\n'
            'Count: %s'
        ) % (false_group.mapped('name'), len(false_group))
        return self._show_notification('False Group', '%s student(s) without gender.' % len(false_group))

    def action_compare_grouped_and_read_group(self):
        self.ensure_one()

        student_model = self.env['odoo.method.grouped.student']
        students = student_model.search([])
        grouped_result = students.grouped('school_id')
        read_group_result = student_model.read_group(
            [],
            ['fee:sum'],
            ['school_id'],
        )

        self.last_result = (
            'grouped() vs read_group()\n\n'
            "grouped(): works on existing recordset, returns {key: recordset}, no aggregation.\n"
            "read_group(): database grouping, supports count, sum, average, min, and max.\n\n"
            'grouped() result:\n%s\n\n'
            'read_group() result:\n%s'
        ) % (self._format_school_groups(grouped_result), read_group_result)
        return self._show_notification('Comparison', 'grouped() and read_group() compared.')

    def action_key_takeaways(self):
        self.ensure_one()

        self.last_result = (
            'Key Takeaways:\n'
            '- grouped() groups an existing recordset.\n'
            '- Database is not called again for grouping.\n'
            '- grouped() does not do aggregation.\n'
            '- grouped() returns a dictionary.\n'
            '- Key = field value.\n'
            '- Value = recordset.\n\n'
            'Use grouped() when you already have records and only need grouping.\n'
            'Use read_group() when count, sum, average, min, or max is needed.'
        )
        return self._show_notification('Key Takeaways', 'grouped() key points shown.')

    def _format_school_groups(self, groups):
        lines = []
        for school, students in groups.items():
            school_name = school.name if school else 'False'
            lines.append('%s -> %s student(s): %s' % (
                school_name,
                len(students),
                students.mapped('name'),
            ))
        return '\n'.join(lines)

    def _format_value_groups(self, groups):
        lines = []
        for key, students in groups.items():
            group_name = key if key else 'False'
            lines.append('%s -> %s student(s): %s' % (
                group_name,
                len(students),
                students.mapped('name'),
            ))
        return '\n'.join(lines)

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
