from odoo import fields, models


class MappedSchool(models.Model):
    _name = 'odoo.orm.mapped.school'
    _description = 'Odoo Mapped Method School Sample'

    name = fields.Char(string="School Name", required=True)
    code = fields.Char(string="Code")
    student_ids = fields.One2many(
        'odoo.orm.mapped.lesson',
        'school_id',
        string="Students",
    )


class MappedTag(models.Model):
    _name = 'odoo.orm.mapped.tag'
    _description = 'Odoo Mapped Method Tag Sample'

    name = fields.Char(string="Tag Name", required=True)


class MappedLesson(models.Model):
    _name = 'odoo.orm.mapped.lesson'
    _description = 'Odoo Mapped Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone")
    student_fees = fields.Float(string="Student Fees")
    active_student = fields.Boolean(string="Active Student", default=True)
    school_id = fields.Many2one('odoo.orm.mapped.school', string="School")
    tag_ids = fields.Many2many('odoo.orm.mapped.tag', string="Tags")
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample schools, tags, iyo students ayaa loo abuurayaa si mapped() examples-ka loogu tijaabiyo.
        self.ensure_one()

        school_a = self.env['odoo.orm.mapped.school'].create({
            'name': 'ABC School',
            'code': 'ABC',
        })
        school_b = self.env['odoo.orm.mapped.school'].create({
            'name': 'Web Academy',
            'code': 'WEB',
        })

        tag_python = self.env['odoo.orm.mapped.tag'].create({'name': 'Python'})
        tag_odoo = self.env['odoo.orm.mapped.tag'].create({'name': 'Odoo'})
        tag_api = self.env['odoo.orm.mapped.tag'].create({'name': 'API'})

        students = self.create([
            {
                'name': 'Ahmed',
                'email': 'ahmed@example.com',
                'phone': '0611111111',
                'student_fees': 100,
                'school_id': school_a.id,
                'tag_ids': [(6, 0, [tag_python.id, tag_odoo.id])],
            },
            {
                'name': 'Ali',
                'email': 'ali@example.com',
                'phone': '0622222222',
                'student_fees': 200,
                'school_id': school_b.id,
                'tag_ids': [(6, 0, [tag_odoo.id, tag_api.id])],
            },
            {
                'name': 'Asha',
                'email': 'asha@example.com',
                'phone': '0633333333',
                'student_fees': 300,
                'school_id': school_a.id,
                'tag_ids': [(6, 0, [tag_python.id])],
            },
            {
                'name': 'Hodan',
                'email': 'hodan@example.com',
                'phone': '0644444444',
                'student_fees': 400,
                'school_id': school_b.id,
                'tag_ids': [(6, 0, [tag_api.id])],
            },
        ])

        self.last_result = "Created schools: %s\nCreated tags: %s\nCreated students: %s" % (
            school_a | school_b,
            tag_python | tag_odoo | tag_api,
            students,
        )
        return self._show_notification('Samples Created', '%s sample student records created.' % len(students))

    def action_mapped_names(self):
        # mapped('name') wuxuu recordset-ka ka soo saarayaa name values list ahaan.
        students = self.search([])
        names = students.mapped('name')

        self.last_result = "Students: %s\nNames from mapped('name'): %s" % (students, names)
        return self._show_notification('Mapped Names', '%s name(s) extracted.' % len(names))

    def action_mapped_emails(self):
        # mapped('email') wuxuu soo celinayaa list of strings.
        students = self.search([])
        emails = students.mapped('email')

        self.last_result = "Emails from mapped('email'): %s" % emails
        return self._show_notification('Mapped Emails', '%s email(s) extracted.' % len(emails))

    def action_mapped_fees_sum(self):
        # Numeric values waxaa lagu dari karaa sum() kadib mapped().
        students = self.search([])
        fees = students.mapped('student_fees')
        total = sum(fees)

        self.last_result = "Fees from mapped('student_fees'): %s\nTotal fees: %s" % (fees, total)
        return self._show_notification('Mapped Fees', 'Total fees: %s' % total)

    def action_mapped_many2one_schools(self):
        # Many2one field mapped() wuxuu soo celiyaa recordset, list ma aha.
        students = self.search([])
        schools = students.mapped('school_id')

        self.last_result = (
            "Students: %s\n"
            "Schools from mapped('school_id'): %s\n"
            "School names: %s"
            % (students, schools, schools.mapped('name'))
        )
        return self._show_notification('Mapped Many2one', '%s school record(s) extracted.' % len(schools))

    def action_mapped_school_names(self):
        # Chained mapped: relation_field.field_name si toos ah ayaa loo isticmaali karaa.
        students = self.search([])
        school_names = students.mapped('school_id.name')

        self.last_result = "School names from mapped('school_id.name'): %s" % school_names
        return self._show_notification('Mapped School Names', '%s school name(s) extracted.' % len(school_names))

    def action_mapped_one2many_students(self):
        # One2many mapped: schools.mapped('student_ids') wuxuu soo celiyaa student recordset.
        schools = self.env['odoo.orm.mapped.school'].search([])
        students = schools.mapped('student_ids')

        self.last_result = (
            "Schools: %s\n"
            "Students from schools.mapped('student_ids'): %s\n"
            "Student names: %s"
            % (schools, students, students.mapped('name'))
        )
        return self._show_notification('Mapped One2many', '%s student record(s) extracted.' % len(students))

    def action_mapped_many2many_tags(self):
        # Many2many mapped: tag_ids wuxuu soo celiyaa tag recordset unique ah.
        students = self.search([])
        tags = students.mapped('tag_ids')

        self.last_result = (
            "Students: %s\n"
            "Tags from mapped('tag_ids'): %s\n"
            "Tag names: %s"
            % (students, tags, tags.mapped('name'))
        )
        return self._show_notification('Mapped Many2many', '%s tag record(s) extracted.' % len(tags))

    def action_compare_loop_and_mapped(self):
        # Traditional loop: values manual ayaa list loogu append-gareeyaa.
        students = self.search([])
        loop_fees = []
        for student in students:
            loop_fees.append(student.student_fees)

        # Better way: mapped() hal line ayuu field values ku soo saarayaa.
        mapped_fees = students.mapped('student_fees')

        self.last_result = (
            "For loop fees: %s\n"
            "mapped('student_fees') fees: %s\n"
            "Loop total: %s\n"
            "Mapped total: %s"
            % (loop_fees, mapped_fees, sum(loop_fees), sum(mapped_fees))
        )
        return self._show_notification('Loop vs Mapped', 'Loop and mapped() were compared.')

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
