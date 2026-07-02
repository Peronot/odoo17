from odoo import api, fields, models


class NameCreateSchool(models.Model):
    _name = 'odoo.orm.name.create.school'
    _description = 'Odoo Name Create School Sample'

    name = fields.Char(string="School Name", required=True)
    code = fields.Char(string="Code")
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
        ],
        string="Status",
        default='draft',
    )

    @api.model
    def name_create(self, name):
        # name_create() waxaa la wacaa marka Many2one quick create lagu abuuro name keliya.
        print("Name Create Method Called")
        print("Name:", name)

        # name_create() ma qaato vals dictionary; wuxuu qaataa string name ah oo keliya.
        school = self.create({
            'name': name,
            'code': 'AUTO',
            'state': 'draft',
        })

        # name_create() waa inuu return-gareeyaa tuple: (record.id, record.display_name).
        return school.id, school.display_name


class NameCreateLesson(models.Model):
    _name = 'odoo.orm.name.create.lesson'
    _description = 'Odoo Name Create Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    school_id = fields.Many2one(
        'odoo.orm.name.create.school',
        string="School",
        help="Type a new school name and choose Create to trigger name_create().",
    )
    quick_create_name = fields.Char(string="Quick Create Name", default="Sunny School")
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_schools(self):
        # Sample schools ayaa loo abuurayaa si Many2one field-ka looga doorto records jira.
        schools = self.env['odoo.orm.name.create.school'].create([
            {
                'name': 'ABC School',
                'code': 'ABC',
                'state': 'confirmed',
            },
            {
                'name': 'Web Academy',
                'code': 'WEB',
                'state': 'draft',
            },
        ])

        self.last_result = "Sample schools created: %s" % schools
        return self._show_notification('Samples Created', '%s sample school(s) created.' % len(schools))

    def action_call_name_create(self):
        # Programmatic example: button-kan wuxuu si toos ah u wacayaa name_create().
        self.ensure_one()

        name = self.quick_create_name or 'New Quick School'
        result = self.env['odoo.orm.name.create.school'].name_create(name)

        # result waa tuple: (id, display_name), recordset ma aha.
        school = self.env['odoo.orm.name.create.school'].browse(result[0])
        self.school_id = school.id
        self.last_result = (
            "Called name_create('%s')\n"
            "Return tuple: %s\n"
            "Created school record: %s\n"
            "School code default: %s\n"
            "School state default: %s"
            % (name, result, school, school.code, school.state)
        )

        return self._show_notification('Name Create Called', 'Quick create returned: %s' % (result,))

    def action_compare_create_and_name_create(self):
        # create() wuxuu qaataa dictionary values badan, wuxuuna return-gareeyaa recordset.
        create_record = self.env['odoo.orm.name.create.school'].create({
            'name': 'Created With Create',
            'code': 'FULL',
            'state': 'confirmed',
        })

        # name_create() wuxuu qaataa name string keliya, wuxuuna return-gareeyaa tuple.
        name_create_result = self.env['odoo.orm.name.create.school'].name_create(
            'Created With Name Create'
        )

        self.last_result = (
            "create() return type: %s\n"
            "create() display: %s\n"
            "name_create() return type: %s\n"
            "name_create() tuple: %s"
            % (
                type(create_record).__name__,
                create_record,
                type(name_create_result).__name__,
                name_create_result,
            )
        )

        return self._show_notification('Create vs Name Create', 'Return types were compared.')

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
