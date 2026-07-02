from odoo import fields, models


class FilteredSchool(models.Model):
    _name = 'odoo.orm.filtered.school'
    _description = 'Odoo Filtered Method School Sample'

    name = fields.Char(string="School Name", required=True)
    code = fields.Char(string="Code")


class FilteredLesson(models.Model):
    _name = 'odoo.orm.filtered.lesson'
    _description = 'Odoo Filtered Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    age = fields.Integer(string="Age")
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string="Gender",
    )
    school_id = fields.Many2one('odoo.orm.filtered.school', string="School")
    active_student = fields.Boolean(string="Active Student", default=True)
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string="Status",
        default='draft',
    )
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample schools iyo students ayaa loo abuurayaa si filtered() examples-ka loogu tijaabiyo.
        self.ensure_one()

        school_a = self.env['odoo.orm.filtered.school'].create({
            'name': 'ABC School',
            'code': 'ABC',
        })
        school_b = self.env['odoo.orm.filtered.school'].create({
            'name': 'Web Academy',
            'code': 'WEB',
        })

        students = self.create([
            {
                'name': 'Ahmed Student',
                'age': 20,
                'gender': 'male',
                'school_id': school_a.id,
                'active_student': True,
                'state': 'confirmed',
            },
            {
                'name': 'Ali Student',
                'age': 17,
                'gender': 'male',
                'school_id': school_b.id,
                'active_student': True,
                'state': 'draft',
            },
            {
                'name': 'Asha Student',
                'age': 25,
                'gender': 'female',
                'school_id': school_a.id,
                'active_student': False,
                'state': 'done',
            },
            {
                'name': 'DDD Learner',
                'age': 30,
                'gender': 'female',
                'school_id': school_b.id,
                'active_student': True,
                'state': 'confirmed',
            },
            {
                'name': 'Odoo DDD Student',
                'age': 16,
                'gender': 'male',
                'school_id': school_a.id,
                'active_student': False,
                'state': 'draft',
            },
        ])

        self.last_result = "Created schools: %s\nCreated students: %s" % (school_a | school_b, students)
        return self._show_notification('Samples Created', '%s sample student records created.' % len(students))

    def action_filter_male_students(self):
        # Search once: recordset hore ayaan soo qaadanay.
        students = self.search([])

        # filtered() wuxuu recordset-ka jira ku kala saarayaa memory dhexdeeda, database mar kale lama wacayo.
        male_students = students.filtered(lambda student: student.gender == 'male')

        self.last_result = self._format_result(students, male_students, 'Male students')
        return self._show_notification('Filtered Male Students', '%s male student(s) found.' % len(male_students))

    def action_filter_adult_students(self):
        # Age filter: students age 18 ama ka weyn.
        students = self.search([])
        adult_students = students.filtered(lambda student: student.age >= 18)

        self.last_result = self._format_result(students, adult_students, 'Adult students age >= 18')
        return self._show_notification('Filtered Adults', '%s adult student(s) found.' % len(adult_students))

    def action_filter_name_contains_ddd(self):
        # Name filter: str() waxaan u isticmaalnay si False/empty name aysan error u keenin.
        students = self.search([])
        ddd_students = students.filtered(lambda student: 'DDD' in str(student.name))

        self.last_result = self._format_result(students, ddd_students, "Students with 'DDD' in name")
        return self._show_notification('Filtered By Name', '%s matching student(s) found.' % len(ddd_students))

    def action_filter_multiple_conditions(self):
        # Multiple conditions: male AND age >= 18.
        students = self.search([])
        result = students.filtered(
            lambda student: student.gender == 'male' and student.age >= 18
        )

        self.last_result = self._format_result(students, result, 'Adult male students')
        return self._show_notification('Multiple Conditions', '%s student(s) matched.' % len(result))

    def action_filter_many2one_school(self):
        # Many2one filter: school name Web ku jiro.
        students = self.search([])
        result = students.filtered(
            lambda student: student.school_id and 'Web' in student.school_id.name
        )

        self.last_result = self._format_result(students, result, 'Students belonging to Web school')
        return self._show_notification('Many2one Filter', '%s student(s) matched.' % len(result))

    def action_filter_active_students(self):
        # Boolean filter: active_student True ah.
        students = self.search([])
        result = students.filtered(lambda student: student.active_student)

        self.last_result = self._format_result(students, result, 'Active students')
        return self._show_notification('Active Students', '%s active student(s) found.' % len(result))

    def action_filter_confirmed_students(self):
        # Selection filter: state confirmed ah.
        students = self.search([])
        result = students.filtered(lambda student: student.state == 'confirmed')

        self.last_result = self._format_result(students, result, 'Confirmed students')
        return self._show_notification('Confirmed Students', '%s confirmed student(s) found.' % len(result))

    def action_compare_search_and_filtered(self):
        # search() wuxuu database query sameeyaa.
        search_result = self.search([('gender', '=', 'male')])

        # filtered() wuxuu recordset hore loo hayo ku filter-gareeyaa memory dhexdeeda.
        all_students = self.search([])
        filtered_result = all_students.filtered(lambda student: student.gender == 'male')

        self.last_result = (
            "search([('gender', '=', 'male')]) result: %s\n"
            "all_students recordset: %s\n"
            "all_students.filtered(lambda student: student.gender == 'male') result: %s\n"
            "Both return recordsets, but filtered() reuses an existing recordset."
            % (search_result, all_students, filtered_result)
        )
        return self._show_notification('Search vs Filtered', 'search() and filtered() were compared.')

    def _format_result(self, original_records, filtered_records, title):
        # Helper method: result-ka casharka ayaan format-gareynaynaa.
        return (
            "%s\n"
            "Original recordset: %s\n"
            "Original count: %s\n"
            "Filtered recordset: %s\n"
            "Filtered count: %s\n"
            "Filtered names: %s"
            % (
                title,
                original_records,
                len(original_records),
                filtered_records,
                len(filtered_records),
                filtered_records.mapped('name'),
            )
        )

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
