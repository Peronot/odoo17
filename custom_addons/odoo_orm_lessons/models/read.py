from pprint import pformat

from odoo import fields, models


class ReadSchool(models.Model):
    _name = 'odoo.orm.read.school'
    _description = 'Odoo Read Method School Sample'

    name = fields.Char(string="School Name", required=True)
    code = fields.Char(string="Code")


class ReadMethodLesson(models.Model):
    _name = 'odoo.orm.read.lesson'
    _description = 'Odoo Read Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    age = fields.Integer(string="Age")
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email Address")
    amount = fields.Float(string="Amount")
    school_id = fields.Many2one('odoo.orm.read.school', string="School")
    active_student = fields.Boolean(string="Active Student", default=True)
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample schools iyo students ayaa loo abuurayaa si read() examples-ka loogu tijaabiyo.
        self.ensure_one()

        school_a = self.env['odoo.orm.read.school'].create({
            'name': 'ABC School',
            'code': 'ABC',
        })
        school_b = self.env['odoo.orm.read.school'].create({
            'name': 'Web Academy',
            'code': 'WEB',
        })

        students = self.create([
            {
                'name': 'Ahmed',
                'age': 20,
                'phone': '12345',
                'email': 'ahmed@example.com',
                'amount': 100,
                'school_id': school_a.id,
            },
            {
                'name': 'Ali',
                'age': 22,
                'phone': '67890',
                'email': 'ali@example.com',
                'amount': 250,
                'school_id': school_b.id,
            },
        ])

        self.last_result = pformat({
            'created_schools': school_a | school_b,
            'created_students': students,
        })
        return self._show_notification('Samples Created', 'Sample schools and students were created.')

    def action_read_current_record(self):
        # self.read() wuxuu current recordset-ka u beddelayaa list of dictionaries.
        data = self.read()

        self.last_result = pformat(data)
        return self._show_notification('Read Current Record', 'Current record was converted to dictionary format.')

    def action_search_and_read_all_fields(self):
        # search() wuxuu soo celiyaa recordset, read() wuxuu recordset-ka u beddelaa JSON-like data.
        records = self.search([], limit=10, order='id desc')
        data = records.read()

        self.last_result = pformat({
            'recordset_from_search': records,
            'read_output': data,
        })
        return self._show_notification('Search + Read', '%s record(s) were read.' % len(records))

    def action_read_specific_fields(self):
        # read(['name', 'school_id']) wuxuu soo celinayaa fields-ka la rabay oo keliya.
        records = self.search([], limit=5, order='id desc')
        data = records.read(['name', 'age', 'school_id'])

        # id si automatic ah ayuu read output-ka ugu jiraa.
        self.last_result = pformat(data)
        return self._show_notification('Read Specific Fields', 'Specific fields were read.')

    def action_read_many2one_default(self):
        # Default load wuxuu Many2one field u soo celiyaa [id, display_name].
        records = self.search([('school_id', '!=', False)], limit=5, order='id desc')
        data = records.read(['name', 'school_id'])

        self.last_result = pformat({
            'description': 'school_id default output is [id, display_name]',
            'data': data,
        })
        return self._show_notification('Many2one Default Read', 'Many2one fields were read with display names.')

    def action_read_many2one_load_none(self):
        # load=None wuxuu Many2one field u soo celiyaa ID keliya halkii [id, display_name] laga heli lahaa.
        records = self.search([('school_id', '!=', False)], limit=5, order='id desc')
        data = records.read(['name', 'school_id'], load=None)

        self.last_result = pformat({
            'description': 'school_id with load=None returns the ID only',
            'data': data,
        })
        return self._show_notification('Many2one Load None', 'Many2one fields were read as raw IDs.')

    def action_empty_recordset_read(self):
        # Empty recordset read() wuxuu soo celiyaa empty list [].
        empty_recordset = self.browse([])
        data = empty_recordset.read()

        self.last_result = pformat({
            'empty_recordset': empty_recordset,
            'read_output': data,
        })
        return self._show_notification('Empty Recordset Read', 'Empty recordset returned an empty list.')

    def action_compare_search_and_read(self):
        # search() waa ORM recordset; read() waa list of dictionaries oo data transfer ku fiican.
        records = self.search([], limit=3, order='id desc')
        data = records.read(['name', 'email', 'school_id'])

        self.last_result = pformat({
            'search_returns_recordset': records,
            'read_returns_list_of_dicts': data,
        })
        return self._show_notification('Search vs Read', 'Recordset and dictionary output were compared.')

    def action_api_export_example(self):
        # API/export example: soo celi fields-ka loo baahan yahay oo keliya, ha soo celin all fields haddii aan loo baahnayn.
        records = self.search([('active_student', '=', True)], limit=10, order='name')
        data = records.read(['name', 'email', 'phone', 'school_id'])

        self.last_result = pformat({
            'api_export_data': data,
            'count': len(data),
        })
        return self._show_notification('API Export Example', '%s active student record(s) prepared.' % len(data))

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
