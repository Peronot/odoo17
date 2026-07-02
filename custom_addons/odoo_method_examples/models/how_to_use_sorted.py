# -*- coding: utf-8 -*-

from html import escape

from odoo import api, fields, models


class OdooMethodSortedSchool(models.Model):
    _name = 'odoo.method.sorted.school'
    _description = 'Sorted Method School'

    name = fields.Char(string='School Name', required=True)
    code = fields.Char(string='Code')


class OdooMethodSortedStudent(models.Model):
    _name = 'odoo.method.sorted.student'
    _description = 'Sorted Method Student'
    _order = 'name'

    name = fields.Char(string='Student Name', required=True)
    age = fields.Integer(string='Age')
    school_id = fields.Many2one('odoo.method.sorted.school', string='School')
    amount = fields.Float(string='Amount')
    active_student = fields.Boolean(string='Active Student', default=True)


class OdooMethodSortedLesson(models.Model):
    _name = 'odoo.method.sorted.lesson'
    _description = 'How to Use Sorted Method in Odoo'

    name = fields.Char(
        string='Lesson Title',
        required=True,
        default='How to use sorted() method in Odoo',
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

        school_model = self.env['odoo.method.sorted.school']
        student_model = self.env['odoo.method.sorted.student']

        school_a = school_model.create({
            'name': 'Mogadishu Tech School',
            'code': 'MTS',
        })
        school_b = school_model.create({
            'name': 'Weblearn Academy',
            'code': 'WLA',
        })

        students = student_model.create([
            {
                'name': 'Ahmed Ali',
                'age': 22,
                'school_id': school_a.id,
                'amount': 150,
                'active_student': True,
            },
            {
                'name': 'Asha Mohamed',
                'age': 19,
                'school_id': school_b.id,
                'amount': 320,
                'active_student': True,
            },
            {
                'name': 'Yusuf Hassan',
                'age': 17,
                'school_id': school_a.id,
                'amount': 90,
                'active_student': False,
            },
            {
                'name': 'Hodan Omar',
                'age': 24,
                'school_id': school_b.id,
                'amount': 210,
                'active_student': True,
            },
        ])

        self.last_result = (
            'Sample records created.\n'
            'Schools: %s\n'
            'Students: %s'
        ) % ((school_a | school_b).mapped('name'), students.mapped('name'))
        return self._show_notification('Samples Created', '%s student records created.' % len(students))

    def action_sort_by_id(self):
        self.ensure_one()

        students = self.env['odoo.method.sorted.student'].search([])
        sorted_students = students.sorted(key=lambda student: student.id)

        self.last_result = (
            'Sort by ID ascending:\n'
            'students.sorted(key=lambda s: s.id)\n\n'
            'Result: %s'
        ) % self._format_students(sorted_students)
        return self._show_notification('sorted()', 'Students sorted by ID ascending.')

    def action_sort_by_name(self):
        self.ensure_one()

        students = self.env['odoo.method.sorted.student'].search([])
        sorted_students = students.sorted(key=lambda student: student.name or '')

        self.last_result = (
            'Sort by Name ascending:\n'
            "students.sorted(key=lambda s: s.name or '')\n\n"
            'Result: %s'
        ) % self._format_students(sorted_students)
        return self._show_notification('sorted()', 'Students sorted by name.')

    def action_sort_by_school_ascending(self):
        self.ensure_one()

        students = self.env['odoo.method.sorted.student'].search([])
        sorted_students = students.sorted(key=lambda student: student.school_id.id)

        self.last_result = (
            'Sort by relational field ascending:\n'
            'students.sorted(key=lambda s: s.school_id.id)\n\n'
            'Result: %s'
        ) % self._format_students(sorted_students)
        return self._show_notification('sorted()', 'Students sorted by school ascending.')

    def action_sort_by_school_descending(self):
        self.ensure_one()

        students = self.env['odoo.method.sorted.student'].search([])
        sorted_students = students.sorted(
            key=lambda student: student.school_id.id,
            reverse=True,
        )

        self.last_result = (
            'Sort by relational field descending:\n'
            'students.sorted(key=lambda s: s.school_id.id, reverse=True)\n\n'
            'Result: %s'
        ) % self._format_students(sorted_students)
        return self._show_notification('sorted()', 'Students sorted by school descending.')

    def action_sort_by_amount_descending(self):
        self.ensure_one()

        students = self.env['odoo.method.sorted.student'].search([])
        sorted_students = students.sorted(
            key=lambda student: student.amount,
            reverse=True,
        )

        self.last_result = (
            'Sort by Amount descending:\n'
            'students.sorted(key=lambda s: s.amount, reverse=True)\n\n'
            'Result: %s'
        ) % self._format_students(sorted_students)
        return self._show_notification('sorted()', 'Students sorted by amount descending.')

    def action_multiple_sorting(self):
        self.ensure_one()

        students = self.env['odoo.method.sorted.student'].search([])
        sorted_students = students.sorted(
            key=lambda student: (
                student.school_id.id,
                student.name or '',
            )
        )

        self.last_result = (
            'Multiple sorting logic:\n'
            "students.sorted(key=lambda s: (s.school_id.id, s.name or ''))\n\n"
            'Meaning: first school_id, then name.\n'
            'Result: %s'
        ) % self._format_students(sorted_students)
        return self._show_notification('sorted()', 'Students sorted by school and name.')

    def action_compare_search_order_and_sorted(self):
        self.ensure_one()

        student_model = self.env['odoo.method.sorted.student']
        search_order_students = student_model.search([], order='school_id')
        students = student_model.search([])
        sorted_students = students.sorted(key=lambda student: student.school_id.id)

        self.last_result = (
            'search(order=...) vs sorted()\n\n'
            "search([], order='school_id') = database sorting\n"
            'students.sorted(key=lambda s: s.school_id.id) = memory sorting on an existing recordset\n\n'
            'search(order=...) result: %s\n'
            'sorted() result: %s'
        ) % (
            self._format_students(search_order_students),
            self._format_students(sorted_students),
        )
        return self._show_notification('Comparison', 'search(order=...) and sorted() compared.')

    def _format_students(self, students):
        lines = [
            '%s | ID: %s | School: %s | Amount: %s'
            % (
                student.name,
                student.id,
                student.school_id.name or '',
                student.amount,
            )
            for student in students
        ]
        if not lines:
            return '[]'
        return '[\n    %s\n]' % ',\n    '.join("'%s'" % line for line in lines)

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
