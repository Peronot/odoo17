from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class MeritAdStudent(models.Model):
    _name = 'merit_ad.student'
    _description = 'Student'
    _order = 'name'

    name = fields.Char(required=True)
    birth_date = fields.Date(string='Birth Date')
    age = fields.Integer(compute='_compute_age', store=True)
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string='Gender',
    )
    blood_group = fields.Selection(
        [
            ('a+', 'A+'),
            ('a-', 'A-'),
            ('b+', 'B+'),
            ('b-', 'B-'),
            ('ab+', 'AB+'),
            ('ab-', 'AB-'),
            ('o+', 'O+'),
            ('o-', 'O-'),
        ],
        string='Blood Group',
    )
    phone = fields.Char()
    email = fields.Char()
    street = fields.Char(string='Address')
    city = fields.Char()
    admission_date = fields.Date(string='Admission Date')
    active = fields.Boolean(default=True)
    class_id = fields.Many2one(
        'merit_ad.school_class',
        string='Class',
        default=lambda self: self._default_class_id(),
        ondelete='restrict',
    )
    school_id = fields.Many2one(
        related='class_id.school_id',
        string='School',
        store=True,
        readonly=True,
    )
    teacher_id = fields.Many2one(
        related='class_id.teacher_id',
        string='Homeroom Teacher',
        store=False,
        readonly=True,
    )

    @api.model
    def _default_class_id(self):
        return self.env['merit_ad.school_class'].search([], limit=1)

    @api.depends('birth_date')
    def _compute_age(self):
        today = fields.Date.context_today(self)
        for student in self:
            if student.birth_date:
                student.age = relativedelta(today, student.birth_date).years
            else:
                student.age = 0

    @api.model
    def get_student_count(self):
        return self.search_count([])

    @api.model
    def create_demo_student(self):
        school_class = self.env['merit_ad.school_class'].search([], limit=1)
        if not school_class:
            return False

        return self.create({
            'name': 'Ali',
            'class_id': school_class.id,
        })

    @api.model
    def get_female_students(self):
        return self.search([('gender', '=', 'female')])

    @api.model
    def get_adult_students(self):
        return self.search([('age', '>', 15)])
