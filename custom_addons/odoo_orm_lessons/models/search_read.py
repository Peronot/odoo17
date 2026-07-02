from pprint import pformat

from odoo import fields, models


class SearchReadLesson(models.Model):
    _name = 'odoo.orm.search.read.lesson'
    _description = 'Odoo Search Read Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    age = fields.Integer(string="Age")
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    amount = fields.Float(string="Amount")
    school_id = fields.Many2one('odoo.orm.read.school', string="School")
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
        # Sample data ayaa loo abuurayaa si search_read() examples-ka loogu tijaabiyo.
        self.ensure_one()

        school_a = self.env['odoo.orm.read.school'].create({
            'name': 'ABC School',
            'code': 'ABC-SR',
        })
        school_b = self.env['odoo.orm.read.school'].create({
            'name': 'Web Academy',
            'code': 'WEB-SR',
        })

        records = self.create([
            {
                'name': 'Ahmed',
                'age': 20,
                'phone': '12345',
                'email': 'ahmed@example.com',
                'amount': 100,
                'school_id': school_a.id,
                'state': 'confirmed',
            },
            {
                'name': 'Ali',
                'age': 22,
                'phone': '67890',
                'email': 'ali@example.com',
                'amount': 250,
                'school_id': school_b.id,
                'state': 'done',
            },
            {
                'name': 'Asha',
                'age': 18,
                'phone': '99999',
                'email': 'asha@example.com',
                'amount': 0,
                'school_id': school_a.id,
                'state': 'draft',
            },
            {
                'name': 'Omar',
                'age': 30,
                'phone': '55555',
                'email': 'omar@example.com',
                'amount': 700,
                'school_id': school_b.id,
                'state': 'confirmed',
            },
        ])

        self.last_result = pformat({
            'created_schools': school_a | school_b,
            'created_students': records,
        })
        return self._show_notification('Samples Created', '%s sample records created.' % len(records))

    def action_search_read_all_records(self):
        # search_read() wuxuu isku daraa search() iyo read(); output-ku waa list of dictionaries.
        data = self.search_read(
            domain=[],
            fields=['name', 'age', 'email', 'school_id', 'state'],
            limit=10,
            order='id desc',
        )

        self.last_result = pformat(data)
        return self._show_notification('Search Read All', '%s record(s) returned.' % len(data))

    def action_search_read_specific_fields(self):
        # fields parameter wuxuu xaddidaa fields-ka la soo celinayo; id si automatic ah ayuu ku imanayaa.
        data = self.search_read(
            domain=[],
            fields=['name', 'school_id'],
            limit=5,
            order='id desc',
        )

        self.last_result = pformat(data)
        return self._show_notification('Specific Fields', 'Specific fields were returned.')

    def action_search_read_with_domain(self):
        # Domain filter: wuxuu soo celinayaa records-ka school_id leh oo amount ka weyn 100.
        data = self.search_read(
            domain=[
                ('school_id', '!=', False),
                ('amount', '>', 100),
            ],
            fields=['name', 'amount', 'school_id'],
            order='amount desc',
        )

        self.last_result = pformat(data)
        return self._show_notification('Domain Search Read', '%s matching record(s).' % len(data))

    def action_search_read_with_limit(self):
        # limit wuxuu xaddidaa tirada dictionaries-ka la soo celinayo.
        data = self.search_read(
            domain=[],
            fields=['name', 'email'],
            limit=4,
            order='id desc',
        )

        self.last_result = pformat(data)
        return self._show_notification('Limit Search Read', '%s record(s) returned.' % len(data))

    def action_search_read_with_offset(self):
        # offset wuxuu dhaafayaa records cayiman; pagination ayuu faa'iido u leeyahay.
        data = self.search_read(
            domain=[],
            fields=['name', 'email'],
            offset=2,
            limit=4,
            order='id desc',
        )

        self.last_result = pformat(data)
        return self._show_notification('Offset Search Read', 'Records were returned after offset=2.')

    def action_search_read_with_order(self):
        # order wuxuu records-ka u kala hormarinayaa field gaar ah.
        data = self.search_read(
            domain=[],
            fields=['name', 'school_id', 'amount'],
            limit=10,
            order='school_id desc, amount desc',
        )

        self.last_result = pformat(data)
        return self._show_notification('Ordered Search Read', 'Records were ordered by school and amount.')

    def action_many2one_output(self):
        # Many2one field sida school_id default ahaan wuxuu ku soo baxaa [id, display_name].
        data = self.search_read(
            domain=[('school_id', '!=', False)],
            fields=['name', 'school_id'],
            limit=5,
            order='id desc',
        )

        self.last_result = pformat({
            'description': 'school_id output is [database_id, display_name]',
            'data': data,
        })
        return self._show_notification('Many2one Output', 'Many2one output format was shown.')

    def action_compare_search_read(self):
        # search() wuxuu soo celiyaa recordset; read() kadib ayaa JSON-like output la helaa.
        domain = [('state', '=', 'confirmed')]
        records = self.search(domain, limit=5, order='id desc')
        read_data = records.read(['name', 'email', 'state'])

        # search_read() labadaas tallaabo hal mar ayuu sameeyaa.
        search_read_data = self.search_read(
            domain=domain,
            fields=['name', 'email', 'state'],
            limit=5,
            order='id desc',
        )

        self.last_result = pformat({
            'search_returns_recordset': records,
            'then_read_returns': read_data,
            'search_read_returns_directly': search_read_data,
        })
        return self._show_notification('Search + Read vs Search Read', 'Both approaches were compared.')

    def action_api_export_example(self):
        # API example: search_read() wuxuu toos u bixiyaa list of dictionaries oo JSON-like ah.
        data = self.search_read(
            domain=[('active_student', '=', True)],
            fields=['name', 'email', 'phone', 'school_id'],
            limit=20,
            order='name',
        )

        self.last_result = pformat({
            'api_export_data': data,
            'count': len(data),
        })
        return self._show_notification('API Export', '%s active student record(s) prepared.' % len(data))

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
