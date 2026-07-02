from odoo import api, fields, models


class NameSearchStudent(models.Model):
    _name = 'odoo.orm.name.search.student'
    _description = 'Odoo Name Search Student Sample'
    _rec_name = 'name'

    name = fields.Char(string="Student Name", required=True)
    code = fields.Char(string="Code")
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string="Gender",
    )
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")

    @api.model
    def _name_search(self, name='', domain=None, operator='ilike', limit=None, order=None):
        # _name_search() waxaa Odoo wacaa marka user-ku Many2one search box wax ku qoro.
        domain = domain or []

        if name:
            # OR domain-kan wuxuu ka raadinayaa name, code, gender, phone, iyo email.
            search_domain = [
                '|', '|', '|', '|',
                ('name', operator, name),
                ('code', operator, name),
                ('gender', operator, name),
                ('phone', operator, name),
                ('email', operator, name),
            ]
            domain = search_domain + domain

        # _name_search() return-kiisu waa IDs/search result, ma aha dictionary ama tuple.
        return self._search(domain, limit=limit, order=order)


class NameSearchLesson(models.Model):
    _name = 'odoo.orm.name.search.lesson'
    _description = 'Odoo Name Search Method Lesson'

    name = fields.Char(string="Lesson Name", required=True)
    student_id = fields.Many2one(
        'odoo.orm.name.search.student',
        string="Student",
        help="Search by name, code, gender, phone, or email to test _name_search().",
    )
    search_term = fields.Char(string="Search Term", default="female")
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_students(self):
        # Sample students ayaa loo abuurayaa si Many2one search-ka loogu tijaabiyo.
        students = self.env['odoo.orm.name.search.student'].create([
            {
                'name': 'Ahmed Student',
                'code': 'STD001',
                'gender': 'male',
                'phone': '0611111111',
                'email': 'ahmed@example.com',
            },
            {
                'name': 'Asha Student',
                'code': 'STD002',
                'gender': 'female',
                'phone': '0622222222',
                'email': 'asha@example.com',
            },
            {
                'name': 'Ali Academy',
                'code': 'WEB003',
                'gender': 'male',
                'phone': '0633333333',
                'email': 'ali@web.example.com',
            },
            {
                'name': 'Hodan Learner',
                'code': 'REF004',
                'gender': 'female',
                'phone': '0644444444',
                'email': 'hodan@example.com',
            },
        ])

        self.last_result = "Sample students created: %s" % students
        return self._show_notification('Samples Created', '%s sample students created.' % len(students))

    def action_test_name_search(self):
        # Programmatic test: _name_search() si toos ah ayaan u wacaynaa si output-ka IDs loo arko.
        self.ensure_one()

        term = self.search_term or ''
        student_model = self.env['odoo.orm.name.search.student']
        student_ids = student_model._name_search(
            name=term,
            domain=[],
            operator='ilike',
            limit=10,
            order='name',
        )
        students = student_model.browse(student_ids)

        self.last_result = (
            "Search term: %s\n"
            "_name_search() returned IDs: %s\n"
            "Matching students: %s\n"
            "Names: %s"
            % (term, student_ids, students, students.mapped('name'))
        )
        return self._show_notification('Name Search Tested', '%s matching student(s) found.' % len(students))

    def action_compare_default_name_search(self):
        # Tusaale sharaxaad: default search badanaa name keliya ayuu eegaa; custom-kan fields badan ayuu eegayaa.
        self.ensure_one()

        term = self.search_term or ''
        student_model = self.env['odoo.orm.name.search.student']
        name_only_students = student_model.search([('name', 'ilike', term)], limit=10, order='name')
        custom_ids = student_model._name_search(term, domain=[], operator='ilike', limit=10, order='name')
        custom_students = student_model.browse(custom_ids)

        self.last_result = (
            "Search term: %s\n"
            "Name-only search records: %s\n"
            "Custom _name_search records: %s\n"
            "Custom search can match name, code, gender, phone, or email."
            % (term, name_only_students, custom_students)
        )
        return self._show_notification('Default vs Custom Search', 'Name-only and custom search were compared.')

    def _show_notification(self, title, message):
        # Helper method: buttons-ka oo dhan waxay isticmaalaan notification isku style ah.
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
