
import json
import time

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class School(models.Model):
    _name = 'wb.school'
    _description = 'School Profile'

    name = fields.Char(string='School Name', required=True)
    # Cashirka 39: reference field-kan waxaa automatic u buuxinaya create() method-ka marka school cusub la save-gareeyo.
    reference = fields.Char(string='Reference', default='New', readonly=True, copy=False)
    age = fields.Integer(string="age",required=True)
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    # Cashirka 38: state field-kan waxaa unlink() validation-ku ku hubinayaa in record la tirtiri karo iyo in kale.
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string='Status',
        default='draft',
        copy=False,
    )
    image = fields.Image(string='School Image')
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.company.currency_id,
        help='Please select the currency.',
    )
    amount = fields.Monetary(
        string='School Fees',
        currency_field='currency_id',
        help='Enter the school fee amount.',
    )
    upload_file = fields.Binary(string='Upload File', copy=False)
    upload_file_name = fields.Char(string='File Name')
    multi_file_ids = fields.Many2many('ir.attachment', string='Multi Files Upload')



    # Cashirka 39: create() method-ka waxaa la wacaa marka record cusub database-ka lagu abuurayo.
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            # Cashirka 39: vals waa dictionary-ga xogta record-ka cusub lagu abuurayo.
            if not vals.get('name'):
                vals['name'] = 'New School'

            # Cashirka 39: validation ka hor super() waxay joojisaa record aan phone lahayn.
            if not vals.get('phone'):
                raise ValidationError('Cashirka 39: Phone number is required.')

            # Cashirka 39: ir.sequence wuxuu sameeyaa reference number sida SCH001, SCH002.
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = self.env['ir.sequence'].next_by_code('wb.school') or 'New'

        # Cashirka 39: super() wuxuu wacayaa create-kii asalka ahaa ee Odoo si record-ka loo abuuro.
        records = super().create(vals_list)

        # Cashirka 39: create() waa inuu soo celiyaa recordset-ka cusub.
        return records

    # Cashirka 41: Helper-kan wuxuu buttons-ka write() lesson-ka ku soo celiyaa notification fudud.
    def _lesson_41_notification(self, title, message):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': message,
                'type': 'info',
                'sticky': False,
            },
        }

    @api.model_create_multi
    def _create(self, vals_list):
        for vals in vals_list:
            age = vals.get('age', 0)
            if age < 18:
                raise ValidationError(
                    "waa in oo kawaynadaa 18"
                )

        return super().create(vals_list)
    # Cashirka 41: write() method-ka waxaa la wacaa marka record horey u jiray la update-gareeyo.
    def write(self, vals):
        # Cashirka 41: self waa recordset-ka la update-gareynayo, vals-na waa fields-ka la beddelay oo keliya.
        print('Cashirka 41: Write method called')
        print('Cashirka 41: Current Recordset:', self)
        print('Cashirka 41: Changed Values:', vals)

        # Cashirka 41: super().write(vals) waa qasab si database-ka si sax ah loogu update-gareeyo.
        result = super().write(vals)

        # Cashirka 41: write() wuxuu soo celiyaa Boolean, badanaa True haddii update-ku guulaysto.
        print('Cashirka 41: Write Result:', result)
        return result

    # Cashirka 41: Custom method-kan wuxuu current school record-ka ku update-gareeyaa write().
    def action_single_update(self):
        self.ensure_one()
        self.write({
            'name': 'Single Update',
            'amount': 50,
        })
        return self._lesson_41_notification(
            'Cashirka 41: Single Update',
            'Current school record-ka waxaa lagu update-gareeyay write().',
        )

    # Cashirka 41: update() waa la isticmaali karaa, laakiin fields badan marka la beddelayo write() ayaa cad.
    def action_update_record(self):
        self.ensure_one()
        self.update({
            'name': 'Update Method',
            'amount': 40,
        })
        return self._lesson_41_notification(
            'Cashirka 41: Update Method',
            'Current school record-ka waxaa lagu update-gareeyay update().',
        )

    # Cashirka 41: Mass write wuxuu records badan isku values ugu update-gareeyaa hal write() call.
    def action_mass_update(self):
        records = self.search([], limit=5)
        records.write({
            'name': 'Mass Editing Name',
            'amount': 1000,
        })
        return self._lesson_41_notification(
            'Cashirka 41: Mass Update',
            '%s school records ayaa hal write() call lagu update-gareeyay.' % len(records),
        )

    # Cashirka 41: Loop write wuxuu record kasta si gooni ah ugu wacaa write() marka values kala duwan loo baahan yahay.
    def action_loop_update(self):
        records = self.search([], limit=5)
        for record in records:
            record.write({
                'name': 'School %s' % record.id,
                'amount': 100,
            })
        return self._lesson_41_notification(
            'Cashirka 41: Loop Update',
            '%s school records ayaa record kasta gooni loogu update-gareeyay.' % len(records),
        )

    # Cashirka 38: unlink() method-ka waxaa la wacaa marka record laga delete-gareynayo database-ka.
    def unlink(self):
        # Cashirka 38: self waa recordset-ka la delete-gareynayo, unlink() na vals parameter ma qaato.
        print('Cashirka 38: Unlink method called')
        print('Cashirka 38: Records to delete:', self)

        # Cashirka 38: Validation ka hor delete, confirmed iyo done records lama tirtiri karo.
        protected_records = self.filtered(lambda record: record.state in ('confirmed', 'done'))
        if protected_records:
            raise UserError('Cashirka 38: Confirmed ama Done school records lama delete-gareyn karo.')

        # Cashirka 38: super().unlink() ayaa sameeya delete-ka dhabta ah ee database-ka.
        result = super().unlink()

        # Cashirka 38: unlink() wuxuu soo celiyaa Boolean, badanaa True haddii delete-ku guulaysto.
        print('Cashirka 38: Unlink Result:', result)
        return result

    # Cashirka 38: Custom method-kan wuxuu current school record-ka ka dhigayaa confirmed si unlink validation loo tijaabiyo.
    def action_confirm_school(self):
        self.write({'state': 'confirmed'})
        return self._lesson_41_notification(
            'Cashirka 38: Confirm School',
            'School record-ka waxaa laga dhigay Confirmed, sidaas darteed unlink() ma tirtiri doono.',
        )

    # Cashirka 38: Custom method-kan wuxuu school record-ka ku celinayaa draft si delete loo oggolaado.
    def action_reset_school_to_draft(self):
        self.write({'state': 'draft'})
        return self._lesson_41_notification(
            'Cashirka 38: Reset Draft',
            'School record-ka waxaa lagu celiyay Draft, unlink() hadda wuu tirtiri karaa.',
        )

    # Cashirka 38: Custom delete button-kan wuxuu tirtirayaa current school record-ka isagoo ensure_one() adeegsanaya.
    def action_delete_current_school(self):
        self.ensure_one()
        self.unlink()
        return {'type': 'ir.actions.act_window_close'}

    # Cashirka 38: Mass delete example wuxuu search() ku helayaa draft schools kadibna unlink() ku tirtirayaa.
    def action_delete_draft_schools(self):
        draft_schools = self.search([('state', '=', 'draft')], limit=5)
        deleted_count = len(draft_schools)
        if draft_schools:
            draft_schools.unlink()
        return self._lesson_41_notification(
            'Cashirka 38: Delete Draft Schools',
            '%s draft school records ayaa unlink() lagu tirtiray.' % deleted_count,
        )

    # Cashirka 45: search([]) wuxuu current model-ka ka soo qaadaa records dhan marka domain empty yahay.
    def action_lesson_45_search_records(self):
        all_schools = self.search([])
        domain_schools = self.search([
            ('name', 'ilike', 'web'),
        ])
        limited_schools = self.search([], limit=5)
        offset_schools = self.search([], limit=5, offset=5)
        ordered_schools = self.search([], order='name desc')
        student_records = self.env['wb.student'].search([], limit=5)

        print('Cashirka 45: All Schools:', all_schools)
        print('Cashirka 45: Domain Schools:', domain_schools)
        print('Cashirka 45: Limited Schools:', limited_schools)
        print('Cashirka 45: Offset Schools:', offset_schools)
        print('Cashirka 45: Ordered Schools:', ordered_schools)
        print('Cashirka 45: Student Records:', student_records)

        return self._lesson_41_notification(
            'Cashirka 45: search()',
            'search() examples ayaa la fuliyay. Output-ka faahfaahsan ka eeg terminal/logs.',
        )

    # Cashirka 45: search domain wuxuu isticmaalaa list of tuples sida [('field', 'operator', value)].
    def action_lesson_45_search_domain(self):
        schools = self.search([
            ('name', 'ilike', 'web'),
            ('amount', '>', 100),
        ], order='amount desc')
        names = ', '.join(schools.mapped('name')) or 'No records'
        return self._lesson_41_notification(
            'Cashirka 45: Domain Search',
            'Records name-koodu web leeyahay amount-kooduna > 100: %s.' % names,
        )

    # Cashirka 45: limit iyo offset waxaa loo isticmaalaa pagination records-ka la soo celinayo.
    def action_lesson_45_search_pagination(self):
        page = 2
        limit = 5
        offset = (page - 1) * limit
        schools = self.search([], limit=limit, offset=offset, order='id')
        names = ', '.join(schools.mapped('name')) or 'No records'
        return self._lesson_41_notification(
            'Cashirka 45: Pagination',
            'Page %s, limit %s, offset %s: %s.' % (page, limit, offset, names),
        )

    # Cashirka 45: search result waa recordset, kadibna write(), unlink(), mapped() iyo methods kale waa lagu wici karaa.
    def action_lesson_45_search_and_update(self):
        schools = self.search([
            ('name', 'ilike', 'web'),
            ('state', '=', 'draft'),
        ], limit=5)
        schools.write({'amount': 500})
        return self._lesson_41_notification(
            'Cashirka 45: Search and Write',
            '%s draft school records ayaa search() lagu helay kadib write() lagu update-gareeyay.' % len(schools),
        )

    # Cashirka 45: search_count() isticmaal haddii tirada keliya loo baahan yahay halkii records la soo qaadi lahaa.
    def action_lesson_45_search_count_example(self):
        schools = self.search([
            ('state', '=', 'draft'),
        ], limit=5)
        count = self.search_count([
            ('state', '=', 'draft'),
        ])
        return self._lesson_41_notification(
            'Cashirka 45: search vs search_count',
            'search(limit=5) wuxuu keenay %s records, search_count() wuxuu tiriyay %s draft schools.' % (len(schools), count),
        )


class StudentGuardian(models.Model):
    _name = 'wb.student.guardian'
    _description = 'Student Guardian'

    name = fields.Char(string='Guardian Name', required=True)
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    student_ids = fields.One2many('wb.student', 'guardian_id', string='Students')


class StudentCourse(models.Model):
    _name = 'wb.student.course'
    _description = 'Student Course'

    name = fields.Char(string='Course Name', required=True)
    code = fields.Char(string='Code')
    student_ids = fields.Many2many(
        'wb.student',
        relation='wb_student_course_rel',
        column1='course_id',
        column2='student_id',
        string='Students',
    )


class SchoolCourses(models.Model):
    _name = 'school.courses'
    _description = 'School Courses'

    name = fields.Char(string='Course Name', required=True)
    code = fields.Char(string='Code')


class SchoolSemester(models.Model):
    _name = 'school.semesters'
    _description = 'Student Semester'

    semester_name = fields.Char(string='Semester Name', required=True)
    semester_number = fields.Integer(string='Semester Number')
    student_id = fields.Many2one(
        comodel_name='wb.student',
        string='Student',
        ondelete='cascade',
    )


class Student(models.Model):
    _name = 'wb.student'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Student Profile'

    name = fields.Char(string='Student Name', required=True, help='Enter the full student name.')
    student_code = fields.Char(string='Student Code', readonly=True, default='New')
    student_name = fields.Char(
        string='Student',
        required=True,
        default='Web Lance',
        index=True,
        copy=False,
        translate=True,
        tracking=True,
        size=20,
        help='Character field example with string, required, default, index, copy, translate, tracking, and size.',
    )
    student_phone = fields.Char(string='Phone Number', size=15)
    student_title = fields.Char(string='Short Title', default='New Student', copy=True)
    readonly_code = fields.Char(string='Readonly Code', readonly=True, default='STD001')
    xml_attribute_demo = fields.Char(string='Python Label', default='XML Override')
    roll_number = fields.Integer()
    student_fees = fields.Float()
    age = fields.Integer(string='Age', compute='_compute_age', store=True, readonly=True)
    exam_marks = fields.Float(string='Exam Marks')
    assignment_marks = fields.Float(string='Assignment Marks')
    total_marks = fields.Float(
        string='Total Marks',
        compute='_compute_total_marks',
        store=True,
        readonly=True,
    )
    average_score = fields.Float(string='Average Score')
    active = fields.Boolean(string='Active', default=True)
    description = fields.Text(string='Description')
    address = fields.Text(
        string='Student Address',
        required=True,
        help='Enter here student address.',
        default='Hello student address',
    )
    # Cashirka 42: copy=False wuxuu ka hortagayaa in notes-kan lagu wareejiyo duplicate record-ka.
    long_notes = fields.Text(string='Long Notes', copy=False)
    readonly_text = fields.Text(
        string='Readonly Text',
        readonly=True,
        default='This text is readonly from Python.',
    )
    xml_text_demo = fields.Text(
        string='Python Text Label',
        default='This field shows how XML can change label, required, readonly, and placeholder.',
    )
    hidden_text = fields.Text(
        string='Hidden Text',
        default='This text field is hidden in the XML view.',
    )
    biography = fields.Html(string='Biography')
    address_html = fields.Html(
        string='Address HTML',
        required=True,
        default='<h1>This is default value from backend</h1>',
        help='This field is used for dynamic HTML content.',
        copy=False,
    )
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        string='Gender',
    )
    status = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string='Status',
        default='draft',
    )
    birth_date = fields.Date(string='Birth Date')
    joining_date = fields.Date(
        string='Joining Date',
        default=fields.Date.today,
        help='Provide here student joining date.',
        copy=False,
        index=True,
    )
    start_date = fields.Date(
        string='Start Date',
        default=lambda self: time.strftime('%Y-01-01'),
    )
    end_date = fields.Date(
        string='End Date',
        default=lambda self: time.strftime('%Y-12-31'),
    )
    joining_datetime = fields.Datetime(
        string='Joining Datetime',
        default=fields.Datetime.now,
        help='This is the joining date and time of the student.',
        copy=False,
    )
    register_time = fields.Datetime(string='Registration Time', default=fields.Datetime.now)
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id,
    )
    school_fee = fields.Monetary(string='School Fee', currency_field='currency_id')
    photo = fields.Image(string='Photo')
    attachment = fields.Binary(string='Attachment')
    attachment_filename = fields.Char(string='Attachment Filename')
    extra_data = fields.Json(string='Extra Data', default=dict)
    school_data = fields.Json(string='School Data')
    school_data_text = fields.Text(string='School Data Preview', readonly=True)
    courses = fields.Many2one(
        comodel_name='school.courses',
        string='Courses',
    )
    semesters = fields.One2many(
        comodel_name='school.semesters',
        inverse_name='student_id',
        string='Semesters',
    )
    custom = fields.Char(
        string='Custom',
        compute='_compute_custom',
        store=True,
    )
    guardian_id = fields.Many2one('wb.student.guardian', string='Guardian')
    school_id = fields.Many2one(
        comodel_name='wb.school',
        string='Select School',
        help='Please select the school profile.',
        index=True,
    )
    school_name = fields.Char(
        string='School Name',
        related='school_id.name',
        readonly=True,
        help='This name comes from the selected school.',
    )
    guardian_phone = fields.Char(string='Guardian Phone', related='guardian_id.phone', readonly=True)
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice',
        help='Select an invoice to display related invoice information.',
    )
    invoice_user_id = fields.Many2one(
        'res.users',
        string='Salesperson',
        related='invoice_id.invoice_user_id',
        store=True,
        readonly=True,
    )
    invoice_date = fields.Date(
        string='Invoice Date',
        related='invoice_id.invoice_date',
        store=True,
        readonly=True,
    )
    course_ids = fields.Many2many(
        'wb.student.course',
        relation='wb_student_course_rel',
        column1='student_id',
        column2='course_id',
        string='Courses',
    )
    reference_id = fields.Reference(
        [
            ('res.partner', 'Contact'),
            ('wb.student.guardian', 'Guardian'),
            ('wb.student.course', 'Course'),
        ],
        string='Reference',
    )
    total_score = fields.Float(string='Total Score', compute='_compute_total_score', store=True)

    # Cashirka 38: Helper-kan wuxuu buttons-ka casharka ku soo celiyaa notification fudud.
    def _lesson_38_notification(self, title, message):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': message,
                'type': 'info',
                'sticky': False,
            },
        }

    # Cashirka 38: default_get() wuxuu diyaariyaa default values marka form cusub la furayo.
    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        if 'student_title' in fields_list:
            res.setdefault('student_title', 'Cashirka 38 Student')
        if 'status' in fields_list:
            res.setdefault('status', 'draft')
        return res

    # Cashirka 38: create() wuxuu abuuraa record cusub, kadibna wuxuu soo celiyaa recordset-ka la abuuray.
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals.setdefault('student_title', 'Created by create() ORM')
        records = super().create(vals_list)
        for record in records:
            if record.student_code == 'New':
                record.with_context(lesson_38_skip_write_message=True).student_code = 'STD%05d' % record.id
        return records

    # Cashirka 38: write() wuxuu update-gareeyaa records jira, wuxuuna soo celiyaa True haddii uu guulaysto.
    def write(self, vals):
        return super().write(vals)

    # Cashirka 38: unlink() wuxuu tirtiiraa records, laakiin business rule ayaan ku celinay records-ka Done.
    def unlink(self):
        done_students = self.filtered(lambda student: student.status == 'done')
        if done_students:
            raise UserError('Cashirka 38: Student status-kiisu yahay Done lama tirtiri karo.')
        return super().unlink()

    # Cashirka 42: copy() wuxuu current record ka sameeyaa duplicate record cusub.
    @api.returns('self', lambda value: value.id)
    def copy(self, default=None):
        # Cashirka 42: copy() badanaa hal record ayuu duplicate-gareeyaa, sidaas darteed ensure_one() ayaa fiican.
        self.ensure_one()

        print('Cashirka 42: Copy method called')
        print('Cashirka 42: Original Record:', self)
        print('Cashirka 42: Default Values Before:', default)

        # Cashirka 42: default=None si ammaan ah dictionary ugu beddel si mutable default problem looga fogaado.
        default = dict(default or {})

        # Cashirka 42: default dictionary-ga wuxuu beddeli karaa values-ka duplicate record-ka.
        default.setdefault('name', '%s (Copy)' % self.name)
        default.setdefault('student_code', 'New')
        default.setdefault('status', 'draft')
        default.setdefault('joining_date', False)
        default.setdefault('joining_datetime', False)
        default.setdefault('long_notes', False)

        # Cashirka 42: super().copy(default=default) ayaa wacaya copy-kii asalka ahaa ee Odoo.
        new_record = super().copy(default=default)

        # Cashirka 42: copy() wuxuu return-gareeyaa recordset-ka cusub ee la duplicate-gareeyay.
        print('Cashirka 42: Duplicated Record:', new_record)
        return new_record

    # Cashirka 42: Custom button method-kan wuxuu current student record-ka ku duplicate-gareeyaa self.copy().
    def action_duplicate_record(self):
        self.ensure_one()
        duplicate_record = self.copy(default={
            'name': '%s (Button Copy)' % self.name,
            'status': 'draft',
            'joining_date': False,
        })
        return self._lesson_38_notification(
            'Cashirka 42: Duplicate Record',
            'Original: %s. Duplicate: %s.' % (self.display_name, duplicate_record.display_name),
        )

    # Cashirka 38: name_create() wuxuu record si degdeg ah ugu abuuraa magaca kaliya.
    @api.model
    def name_create(self, name):
        record = self.create({
            'name': name,
            'student_name': name,
        })
        return record.id, record.display_name

    # Cashirka 38: _name_search() wuxuu xoojiyaa raadinta Many2one dropdown-ka.
    @api.model
    def _name_search(self, name, domain=None, operator='ilike', limit=None, order=None):
        domain = list(domain or [])
        if name:
            domain = [
                '|', '|',
                ('name', operator, name),
                ('student_code', operator, name),
                ('student_phone', operator, name),
            ] + domain
        return self._search(domain, limit=limit, order=order)

    @api.depends('birth_date')
    def _compute_age(self):
        today = fields.Date.today()
        for record in self:
            if not record.birth_date:
                record.age = 0
                continue
            record.age = (
                today.year
                - record.birth_date.year
                - ((today.month, today.day) < (record.birth_date.month, record.birth_date.day))
            )

    @api.onchange('birth_date')
    def _onchange_birth_date(self):
        self._compute_age()

    @api.constrains('birth_date')
    def _check_birth_date(self):
        today = fields.Date.today()
        for record in self:
            if record.birth_date and record.birth_date > today:
                raise ValidationError('Birth Date cannot be in the future.')

    @api.depends('average_score')
    def _compute_total_score(self):
        for record in self:
            record.total_score = record.average_score * 2

    @api.depends('exam_marks', 'assignment_marks')
    def _compute_total_marks(self):
        for record in self:
            record.total_marks = record.exam_marks + record.assignment_marks

    @api.depends('name', 'age')
    def _compute_custom(self):
        for record in self:
            record.custom = '%s - %s' % (record.name or '', record.age or 0)

    def action_store_json_data(self):
        for record in self:
            if not record.id:
                raise UserError('Please save the student record before storing JSON data.')
            school_data = {
                'name': record.name,
                'id': record.id,
                'fees': record.student_fees,
                'gender': record.gender,
            }
            record.school_data = school_data
            record.school_data_text = json.dumps(school_data, indent=4)

    # Cashirka 40: Custom method-kan waxaa laga wacayaa button, wuxuuna muujinayaa recordset-ka hadda la joogo.
    def action_print_clicked(self):
        for record in self:
            print('Cashirka 40: Custom Method clicked for student:', record.display_name)
        return self._lesson_38_notification(
            'Cashirka 40: Custom Method',
            'Button-ka Custom Method waa la riixay. Output-ka print() ka eeg terminal/logs.',
        )

    # Cashirka 40: Custom button method-kan wuxuu isticmaalaa validation iyo write() si student loo confirm-gareeyo.
    def action_confirm_student(self):
        for record in self:
            if record.age < 18:
                raise ValidationError('Cashirka 40: Student age must be 18 or above.')
            record.write({'status': 'confirmed'})
        return self._lesson_38_notification(
            'Cashirka 40: Confirm',
            'Student-ka waxaa lagu beddelay Confirmed iyadoo custom method uu wacay write().',
        )

    # Cashirka 40: Custom method-kan wuxuu dhexdiisa ku wacayaa ORM create() si school cusub loo abuuro.
    def action_create_school_from_student(self):
        self.ensure_one()
        school = self.env['wb.school'].create({
            'name': '%s School' % self.name,
            'phone': self.student_phone or '000000',
            'email': self._email_from_student_name(),
        })
        self.school_id = school.id
        return self._lesson_38_notification(
            'Cashirka 40: Create School',
            'School cusub ayaa lagu abuuray custom method: %s.' % school.display_name,
        )

    # Cashirka 40: Custom method-kan wuxuu hal call ku abuuraa records badan si @api.model_create_multi loo arko.
    def action_create_multiple_schools(self):
        schools = self.env['wb.school'].create([
            {'name': 'Cashirka 40 School 1', 'phone': '061000001'},
            {'name': 'Cashirka 40 School 2', 'phone': '061000002'},
            {'name': 'Cashirka 40 School 3', 'phone': '061000003'},
            {'name': 'Cashirka 40 School 4', 'phone': '061000004'},
            {'name': 'Cashirka 40 School 5', 'phone': '061000005'},
        ])
        return self._lesson_38_notification(
            'Cashirka 40: Multiple Create',
            '%s schools ayaa hal custom method lagu abuuray.' % len(schools),
        )

    # Cashirka 40: Public method-kan wuxuu wacayaa private/helper method isla model-ka ku jira.
    def action_mark_done(self):
        self._set_done_state()
        return self._lesson_38_notification(
            'Cashirka 40: Done',
            'Student-ka waxaa Done ka dhigay helper method _set_done_state().',
        )

    # Cashirka 40: Helper/private method convention ahaan wuxuu ku bilaabmaa underscore, button si toos ah looguma xiro.
    def _set_done_state(self):
        for record in self:
            record.status = 'done'

    # Cashirka 40: Helper method-kan wuxuu diyaarinayaa email placeholder ah marka custom method create() wacayo.
    def _email_from_student_name(self):
        self.ensure_one()
        clean_name = (self.name or 'student').strip().lower().replace(' ', '.')
        return '%s@example.com' % clean_name

    # Cashirka 38: Custom method-kan wuxuu model kale ka delete-gareynayaa school-ka student-ka ku xiran.
    def action_delete_related_school(self):
        self.ensure_one()
        school = self.school_id.exists()
        if not school:
            raise UserError('Cashirka 38: Student-kan school kuma xirna ama school record-ku ma jiro.')
        school_name = school.display_name
        school.unlink()
        self.school_id = False
        return self._lesson_38_notification(
            'Cashirka 38: Delete Related School',
            'School record-ka %s waxaa lagu tirtiray unlink().' % school_name,
        )

    # Cashirka 38: Custom method-kan wuxuu browse([ids]), exists(), iyo mass unlink() ku tusayaa delete records badan.
    def action_delete_school_records_with_exists(self):
        schools = self.env['wb.school'].search([('state', '=', 'draft')], limit=5)
        school_ids = schools.ids
        schools = self.env['wb.school'].browse(school_ids).exists()
        deleted_count = len(schools)
        if schools:
            schools.unlink()
        return self._lesson_38_notification(
            'Cashirka 38: Mass Delete',
            '%s draft school records ayaa lagu tirtiray browse(), exists(), iyo unlink().' % deleted_count,
        )

    # Cashirka 44: exists() wuxuu xaqiijiyaa in browse() recordset-ku run ahaan database-ka ku jiro.
    def action_lesson_44_check_school_exists(self):
        self.ensure_one()
        school_id = self.school_id.id or 999999999
        school = self.env['wb.school'].browse(school_id)
        existing_school = school.exists()
        if not existing_school:
            raise UserError('Cashirka 44: Record set is not available: %s' % school)
        return self._lesson_38_notification(
            'Cashirka 44: exists()',
            'School record-ka wuu jiraa: %s.' % existing_school.display_name,
        )

    # Cashirka 44: exists() ka hor write() wuxuu ka hortagayaa update record aan database-ka ku jirin.
    def action_lesson_44_exists_before_write(self):
        self.ensure_one()
        school = self.school_id.exists()
        if not school:
            raise UserError('Cashirka 44: School record does not exist.')
        school.write({
            'name': 'Cashirka 44 Updated School',
        })
        return self._lesson_38_notification(
            'Cashirka 44: exists() before write',
            'School record-ka waxaa la update-gareeyay kadib markii exists() xaqiijiyay.',
        )

    # Cashirka 44: Safe filtering wuxuu records.exists() ku reebayaa records-ka database-ka ku jira oo keliya.
    def action_lesson_44_safe_delete_schools(self):
        school_ids = self.env['wb.school'].search([('state', '=', 'draft')], limit=4).ids
        school_ids.append(999999999)
        schools = self.env['wb.school'].browse(school_ids)
        existing_schools = schools.exists()
        if not existing_schools:
            raise UserError('Cashirka 44: No valid school records found.')
        deleted_count = len(existing_schools)
        existing_schools.unlink()
        return self._lesson_38_notification(
            'Cashirka 44: Safe Delete',
            '%s valid school records ayaa la tirtiray; IDs aan jirin exists() ayaa saaray.' % deleted_count,
        )

    # Cashirka 44: Strict validation wuxuu joojinayaa process-ka haddii mid ka mid ah IDs-ka la browse-gareeyay maqan yahay.
    def action_lesson_44_strict_exists_check(self):
        school_ids = self.env['wb.school'].search([], limit=4).ids
        school_ids.append(999999999)
        schools = self.env['wb.school'].browse(school_ids)
        existing_schools = schools.exists()
        if len(existing_schools) != len(schools):
            raise UserError('Cashirka 44: Some school records are not available.')
        return self._lesson_38_notification(
            'Cashirka 44: Strict Check',
            'Dhammaan school records-ka la browse-gareeyay database-ka way ku jiraan.',
        )

    # Cashirka 38: browse(), read(), exists(), get_metadata(), iyo ensure_one() hal button ayaa lagu tijaabinayaa.
    def action_lesson_38_browse_read(self):
        self.ensure_one()
        student = self.env['wb.student'].browse(self.id)
        if not student.exists():
            raise UserError('Cashirka 38: Record-kan database-ka kuma jiro.')
        data = student.read(['name', 'age', 'student_code', 'status'])[0]
        metadata = student.get_metadata()[0]
        message = (
            'browse(%s) ayaa keenay %s. '
            'read() data: %s. '
            'create_uid: %s.'
        ) % (
            self.id,
            student.display_name,
            data,
            metadata.get('create_uid', False),
        )
        return self._lesson_38_notification('Cashirka 38: browse/read', message)

    # Cashirka 38: search() iyo search_count() database-ka ayay ka raadiyaan records condition leh.
    def action_lesson_38_search_count(self):
        adult_count = self.search_count([('age', '>=', 18)])
        active_students = self.search([('active', '=', True)], limit=5)
        names = ', '.join(active_students.mapped('name')) or 'No active students'
        message = 'search_count(age >= 18) = %s. search(active=True, limit=5) = %s.' % (adult_count, names)
        return self._lesson_38_notification('Cashirka 38: search/search_count', message)

    # Cashirka 38: filtered(), mapped(), iyo sorted() waxay ka shaqeeyaan recordset hore loo helay.
    def action_lesson_38_recordset_tools(self):
        students = self.search([])
        adult_students = students.filtered(lambda student: student.age >= 18)
        student_names = students.mapped('name')
        sorted_students = students.sorted(key=lambda student: student.age, reverse=True)
        top_student = sorted_students[:1].display_name if sorted_students else 'No students'
        message = (
            'filtered(age >= 18) = %s records. '
            'mapped(name) = %s. '
            'sorted(age desc) first = %s.'
        ) % (
            len(adult_students),
            ', '.join(student_names[:5]) or 'No names',
            top_student,
        )
        return self._lesson_38_notification('Cashirka 38: recordset tools', message)

    # Cashirka 38: read_group() wuxuu sameeyaa grouping/aggregation, fields_get() wuxuu akhriyaa field metadata.
    def action_lesson_38_read_group_fields(self):
        grouped_data = self.read_group(
            domain=[],
            fields=['student_fees:sum'],
            groupby=['gender'],
        )
        fields_info = self.fields_get(
            ['name', 'age', 'student_fees'],
            ['string', 'type', 'required'],
        )
        field_names = ', '.join('%s:%s' % (name, info['type']) for name, info in fields_info.items())
        message = 'read_group(gender) groups = %s. fields_get() = %s.' % (len(grouped_data), field_names)
        return self._lesson_38_notification('Cashirka 38: read_group/fields_get', message)
