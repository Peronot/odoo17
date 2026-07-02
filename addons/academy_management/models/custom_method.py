from odoo import fields, models
from odoo.exceptions import ValidationError


class CustomMethodLesson(models.Model):
    _name = 'academy_management.custom.method.lesson'
    _description = 'Odoo Custom Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    age = fields.Integer(string="Age", default=18)
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string="Status",
        default='draft',
    )
    created_student_ids = fields.Many2many(
        'academy_management.student',
        'academy_custom_method_student_rel',
        'lesson_id',
        'student_id',
        string="Created Students",
        readonly=True,
    )
    note = fields.Text(string="Lesson Note")

    def action_print_clicked(self):
        # Button method caadi ah: XML button type="object" ayaa method-kan wacaya.
        for record in self:
            print("Custom method clicked")
            print("Current record:", record)

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Custom Method',
                'message': 'Button-ka custom method waa la riixay. Logs-ka ka fiiri print output-ka.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_confirm_student(self):
        # Validation ka hor action-ka: haddii age ka yar yahay 18, error ayaa la tusayaa user-ka.
        for record in self:
            if record.age < 18:
                raise ValidationError("Student age must be 18 or above.")
            record.write({'state': 'confirmed'})

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Confirmed',
                'message': 'Student-ka waa la confirmed gareeyay.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_create_student(self):
        # Custom method dhexdiisa waxaan ku wacaynaa ORM create() si record cusub loo abuuro.
        for record in self:
            student = self.env['academy_management.student'].create({
                'name': record.name,
                'phone': record.phone or '000000000',
                'email': record.email,
            })
            record.created_student_ids = [(4, student.id)]

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Student Created',
                'message': 'Hal student record ayaa laga abuuray custom method-ka.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_create_multiple_students(self):
        # create() wuxuu qaadan karaa list of dictionaries si records badan hal mar loo abuuro.
        for record in self:
            students = self.env['academy_management.student'].create([
                {
                    'name': '%s 1' % record.name,
                    'phone': record.phone or '000000001',
                    'email': record.email,
                },
                {
                    'name': '%s 2' % record.name,
                    'phone': record.phone or '000000002',
                    'email': record.email,
                },
                {
                    'name': '%s 3' % record.name,
                    'phone': record.phone or '000000003',
                    'email': record.email,
                },
            ])
            record.created_student_ids = [(4, student.id) for student in students]

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Students Created',
                'message': 'Records badan ayaa lagu abuuray hal custom method.',
                'type': 'success',
                'sticky': False,
            },
        }

    def action_done(self):
        # Public method-kan button ayaa wacaya, kadib wuxuu u gudbinayaa helper/private method.
        self._set_done_state()

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Done',
                'message': 'State-ka waxaa loo beddelay Done.',
                'type': 'success',
                'sticky': False,
            },
        }

    def _set_done_state(self):
        # Method-ka _ ku bilowda waa helper/private method gudaha model-ka laga isticmaalo.
        for record in self:
            record.state = 'done'
