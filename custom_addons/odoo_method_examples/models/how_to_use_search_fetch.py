# -*- coding: utf-8 -*-

from html import escape

from odoo import api, fields, models


class OdooMethodSearchFetchSchool(models.Model):
    _name = 'odoo.method.search.fetch.school'
    _description = 'Search Fetch Method School'
    _order = 'name'

    name = fields.Char(string='School Name', required=True)
    code = fields.Char(string='Code')
    student_count = fields.Integer(string='Student Count')
    active_school = fields.Boolean(string='Active School', default=True)


class OdooMethodSearchFetchLesson(models.Model):
    _name = 'odoo.method.search.fetch.lesson'
    _description = 'How to Use Search Fetch Method in Odoo'

    name = fields.Char(
        string='Lesson Title',
        required=True,
        default='How to use search_fetch() method in Odoo',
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

        school_model = self.env['odoo.method.search.fetch.school']
        schools = school_model.create([
            {
                'name': 'ABC School',
                'code': 'ABC',
                'student_count': 25,
                'active_school': True,
            },
            {
                'name': 'Weblearn Academy',
                'code': 'WEB',
                'student_count': 40,
                'active_school': True,
            },
            {
                'name': 'Mogadishu Tech School',
                'code': 'MTS',
                'student_count': 18,
                'active_school': True,
            },
            {
                'name': 'Web Development School',
                'code': 'WDS',
                'student_count': 30,
                'active_school': False,
            },
            {
                'name': 'Future School',
                'code': 'FTR',
                'student_count': 12,
                'active_school': True,
            },
        ])

        self.last_result = (
            'Sample records created.\n'
            'Schools:\n%s'
        ) % self._format_schools(schools)
        return self._show_notification('Samples Created', '%s school records created.' % len(schools))

    def action_basic_search_fetch(self):
        self.ensure_one()

        schools = self.env['odoo.method.search.fetch.school'].search_fetch(
            [],
            ['name'],
        )

        self.last_result = (
            'Basic Example:\n'
            "schools = self.env['odoo.method.search.fetch.school'].search_fetch(\n"
            '    [],\n'
            "    ['name']\n"
            ')\n\n'
            'Return Type: Recordset\n'
            'Recordset: %s\n\n'
            'Fetched field: name\n'
            'Records:\n%s'
        ) % (schools, self._format_schools(schools))
        return self._show_notification('search_fetch()', '%s school record(s) found.' % len(schools))

    def action_fetch_multiple_fields(self):
        self.ensure_one()

        schools = self.env['odoo.method.search.fetch.school'].search_fetch(
            [],
            ['name', 'code', 'student_count'],
        )

        self.last_result = (
            'Fetch Multiple Fields:\n'
            "schools = self.env['odoo.method.search.fetch.school'].search_fetch(\n"
            '    [],\n'
            "    ['name', 'code', 'student_count']\n"
            ')\n\n'
            'search_fetch() returns recordset, not list of dictionaries.\n'
            'Records:\n%s'
        ) % self._format_schools(schools)
        return self._show_notification('Multiple Fields', 'Multiple fields fetched into cache.')

    def action_using_domain(self):
        self.ensure_one()

        schools = self.env['odoo.method.search.fetch.school'].search_fetch(
            [('name', 'ilike', 'Web')],
            ['name', 'code'],
        )

        self.last_result = (
            'Using Domain:\n'
            "schools = self.env['odoo.method.search.fetch.school'].search_fetch(\n"
            "    [('name', 'ilike', 'Web')],\n"
            "    ['name', 'code']\n"
            ')\n\n'
            'Meaning: name contains Web.\n'
            'Records:\n%s'
        ) % self._format_schools(schools)
        return self._show_notification('Domain', '%s matching school(s).' % len(schools))

    def action_using_limit_offset(self):
        self.ensure_one()

        schools = self.env['odoo.method.search.fetch.school'].search_fetch(
            [],
            ['name'],
            offset=1,
            limit=2,
            order='name',
        )

        self.last_result = (
            'Using Offset and Limit:\n'
            "schools = self.env['odoo.method.search.fetch.school'].search_fetch(\n"
            '    [],\n'
            "    ['name'],\n"
            '    offset=1,\n'
            '    limit=2,\n'
            "    order='name'\n"
            ')\n\n'
            'Meaning: skip 1 record, then return 2 records.\n'
            'Records:\n%s'
        ) % self._format_schools(schools)
        return self._show_notification('Limit / Offset', '%s school record(s) returned.' % len(schools))

    def action_using_order(self):
        self.ensure_one()

        schools = self.env['odoo.method.search.fetch.school'].search_fetch(
            [],
            ['name', 'student_count'],
            order='name desc',
        )

        self.last_result = (
            'Using Order:\n'
            "schools = self.env['odoo.method.search.fetch.school'].search_fetch(\n"
            '    [],\n'
            "    ['name', 'student_count'],\n"
            "    order='name desc'\n"
            ')\n\n'
            'Records are sorted by name descending.\n'
            'Records:\n%s'
        ) % self._format_schools(schools)
        return self._show_notification('Order', 'Schools ordered by name descending.')

    def action_compare_methods(self):
        self.ensure_one()

        school_model = self.env['odoo.method.search.fetch.school']
        search_records = school_model.search([], limit=3)
        search_fetch_records = school_model.search_fetch([], ['name'], limit=3)
        search_read_result = school_model.search_read([], ['name'], limit=3)

        self.last_result = (
            'search() vs search_fetch() vs search_read()\n\n'
            'search() = Find records, returns recordset.\n'
            'fetch() = Load selected fields into cache, returns no data.\n'
            'search_fetch() = Find records + fetch fields, returns recordset.\n'
            'search_read() = Find records + return dictionary data.\n\n'
            'search() result:\n%s\n\n'
            'search_fetch() result:\n%s\n\n'
            'search_read() result:\n%s'
        ) % (
            search_records,
            search_fetch_records,
            search_read_result,
        )
        return self._show_notification('Comparison', 'search, search_fetch, and search_read compared.')

    def action_common_mistakes(self):
        self.ensure_one()

        self.last_result = (
            'Common Mistake 1: Wrong Expectation\n\n'
            "schools = self.env['odoo.method.search.fetch.school'].search_fetch([], ['name'])\n"
            'print(schools)\n\n'
            'Wrong expectation:\n'
            "[{'name': 'ABC School'}]\n\n"
            'Actual output:\n'
            'odoo.method.search.fetch.school(1, 2, 3)\n\n'
            'Reason:\n'
            'search_fetch() returns recordset, not list of dictionaries.\n\n'
            'Common Mistake 2: Wrong Field Name\n\n'
            "self.env['odoo.method.search.fetch.school'].search_fetch([], ['student'])\n\n"
            'If the correct field is student_count, use:\n'
            "['student_count']"
        )
        return self._show_notification('Common Mistakes', 'Common search_fetch mistakes shown.')

    def action_key_takeaways(self):
        self.ensure_one()

        self.last_result = (
            'Key Takeaways:\n'
            '- search_fetch() = search() + fetch().\n'
            '- It returns a recordset.\n'
            '- It does not return list of dictionaries.\n'
            '- Selected fields are loaded into cache memory.\n'
            '- Use domain to reduce query size.\n'
            '- Use limit when records are many.\n'
            '- Use search_read() if you need JSON-like dictionary output.\n\n'
            'Syntax:\n'
            'search_fetch(domain, field_names, offset=0, limit=None, order=None)'
        )
        return self._show_notification('Key Takeaways', 'search_fetch() key points shown.')

    def _format_schools(self, schools):
        lines = [
            '%s | ID: %s | Code: %s | Students: %s | Active: %s'
            % (
                school.name,
                school.id,
                school.code or '',
                school.student_count,
                school.active_school,
            )
            for school in schools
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
