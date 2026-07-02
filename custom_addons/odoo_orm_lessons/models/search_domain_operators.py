from odoo import fields, models


class SearchDomainOperatorLesson(models.Model):
    _name = 'odoo.orm.search.domain.operator.lesson'
    _description = 'Odoo Search Domain Operators Lesson'
    _parent_name = 'parent_id'
    _parent_store = True
    _rec_name = 'name'

    name = fields.Char(string="Name", required=True)
    amount = fields.Float(string="Amount")
    age = fields.Integer(string="Age")
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
        ],
        string="Status",
        default='draft',
    )
    parent_id = fields.Many2one(
        'odoo.orm.search.domain.operator.lesson',
        string="Parent Record",
        index=True,
        ondelete='cascade',
    )
    child_ids = fields.One2many(
        'odoo.orm.search.domain.operator.lesson',
        'parent_id',
        string="Child Records",
    )
    parent_path = fields.Char(index=True)
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample records ayaa casharka loo abuurayaa si domain operators-ka loogu tijaabiyo.
        self.ensure_one()

        parent = self.create({
            'name': 'Web Academy Parent',
            'amount': 100,
            'age': 30,
            'state': 'confirmed',
        })

        children = self.create([
            {
                'name': 'Web School',
                'amount': 100,
                'age': 20,
                'state': 'draft',
                'parent_id': parent.id,
            },
            {
                'name': 'ABC School',
                'amount': 250,
                'age': 17,
                'state': 'confirmed',
                'parent_id': parent.id,
            },
            {
                'name': 'XYZ School',
                'amount': 0,
                'age': 25,
                'state': 'done',
                'parent_id': parent.id,
            },
            {
                'name': 'Ahmed Institute',
                'amount': 75,
                'age': 19,
                'state': 'draft',
            },
            {
                'name': 'Ali Academy',
                'amount': 500,
                'age': 22,
                'state': 'confirmed',
            },
            {
                'name': 'web lower school',
                'amount': 90,
                'age': 18,
                'state': 'draft',
                'parent_id': parent.id,
            },
            {
                'name': 'WEB UPPER SCHOOL',
                'amount': 1000,
                'age': 40,
                'state': 'done',
                'parent_id': parent.id,
            },
        ])

        self.last_result = "Created parent: %s\nCreated children: %s" % (parent, children)
        return self._show_notification('Samples Created', '%s sample records created.' % (len(children) + 1))

    def action_equal_comparison_operators(self):
        # '=' operator: wuxuu raadiyaa records amount-koodu yahay 100.
        equal_records = self.search([('amount', '=', 100)])

        # '!=' operator: wuxuu raadiyaa records aan amount-koodu ahayn 100.
        not_equal_records = self.search([('amount', '!=', 100)])

        # '>' operator: wuxuu raadiyaa amount ka weyn 0.
        greater_records = self.search([('amount', '>', 0)])

        # '>=' operator: wuxuu raadiyaa amount 100 ama ka weyn.
        greater_equal_records = self.search([('amount', '>=', 100)])

        # '<' operator: wuxuu raadiyaa amount ka yar 100.
        less_records = self.search([('amount', '<', 100)])

        # '<=' operator: wuxuu raadiyaa amount 100 ama ka yar.
        less_equal_records = self.search([('amount', '<=', 100)])

        self.last_result = (
            "= amount 100: %s\n"
            "!= amount 100: %s\n"
            "> amount 0: %s\n"
            ">= amount 100: %s\n"
            "< amount 100: %s\n"
            "<= amount 100: %s"
            % (
                equal_records,
                not_equal_records,
                greater_records,
                greater_equal_records,
                less_records,
                less_equal_records,
            )
        )
        return self._show_notification('Comparison Operators', 'Comparison operators were tested.')

    def action_in_operators(self):
        # 'in' operator: wuxuu raadiyaa values ku jira list-ka la bixiyay.
        in_records = self.search([
            ('name', 'in', ['Web School', 'ABC School', 'XYZ School']),
        ])

        # 'not in' operator: wuxuu reebayaa values ku jira list-ka la bixiyay.
        not_in_records = self.search([
            ('name', 'not in', ['Web School', 'ABC School']),
        ])

        self.last_result = "IN records: %s\nNOT IN records: %s" % (in_records, not_in_records)
        return self._show_notification('IN Operators', 'IN and NOT IN operators were tested.')

    def action_like_operators(self):
        # 'like' operator: case sensitive search ayuu sameeyaa.
        like_records = self.search([('name', 'like', 'Web')])

        # 'not like' operator: wuxuu reebayaa names-ka case sensitive ah ee Web leh.
        not_like_records = self.search([('name', 'not like', 'Web')])

        # 'ilike' operator: case insensitive search ayuu sameeyaa.
        ilike_records = self.search([('name', 'ilike', 'web')])

        # 'not ilike' operator: wuxuu reebayaa names-ka web leh iyadoo case aan la eegayn.
        not_ilike_records = self.search([('name', 'not ilike', 'web')])

        # '=like' operator: pattern-ka si sax ah ayuu u isticmaalaa, tusaale Web% prefix search.
        equal_like_records = self.search([('name', '=like', 'Web%')])

        # '=ilike' operator: case insensitive pattern search, tusaale web%.
        equal_ilike_records = self.search([('name', '=ilike', 'web%')])

        self.last_result = (
            "LIKE Web: %s\n"
            "NOT LIKE Web: %s\n"
            "ILIKE web: %s\n"
            "NOT ILIKE web: %s\n"
            "=LIKE Web%%: %s\n"
            "=ILIKE web%%: %s"
            % (
                like_records,
                not_like_records,
                ilike_records,
                not_ilike_records,
                equal_like_records,
                equal_ilike_records,
            )
        )
        return self._show_notification('LIKE Operators', 'LIKE operators were tested.')

    def action_hierarchy_operators(self):
        # child_of iyo parent_of waxay u baahan yihiin hierarchical model leh parent_id.
        parent = self.search([('name', '=', 'Web Academy Parent')], limit=1)
        child = self.search([('name', '=', 'ABC School')], limit=1)

        # 'child_of' operator: parent record iyo dhammaan children-kiisa ayuu soo celinayaa.
        child_of_records = self.search([('id', 'child_of', parent.id)]) if parent else self.browse()

        # 'parent_of' operator: record-ka la bixiyay parent records-kiisa ayuu soo celinayaa.
        parent_of_records = self.search([('id', 'parent_of', child.id)]) if child else self.browse()

        self.last_result = "CHILD_OF parent: %s\nPARENT_OF child: %s" % (child_of_records, parent_of_records)
        return self._show_notification('Hierarchy Operators', 'child_of and parent_of operators were tested.')

    def action_any_operators(self):
        # 'any' operator: One2many child_ids dhexdiisa ayuu ka raadinayaa child name leh web.
        any_records = self.search([
            ('child_ids', 'any', [('name', 'ilike', 'web')]),
        ])

        # 'not any' operator: wuxuu helayaa records aan lahayn child name leh web.
        not_any_records = self.search([
            ('child_ids', 'not any', [('name', 'ilike', 'web')]),
        ])

        self.last_result = "ANY child name ilike web: %s\nNOT ANY child name ilike web: %s" % (
            any_records,
            not_any_records,
        )
        return self._show_notification('ANY Operators', 'ANY and NOT ANY operators were tested.')

    def action_logical_operators(self):
        # AND default ahaan waa domain tuples isku xiga: name ilike web AND amount > 100.
        and_records = self.search([
            ('name', 'ilike', 'web'),
            ('amount', '>', 100),
        ])

        # OR waxaa lagu qoraa '|': name = Ahmed Institute OR name = Ali Academy.
        or_records = self.search([
            '|',
            ('name', '=', 'Ahmed Institute'),
            ('name', '=', 'Ali Academy'),
        ])

        # NOT waxaa lagu qoraa '!': records-ka aan draft ahayn.
        not_records = self.search([
            '!',
            ('state', '=', 'draft'),
        ])

        self.last_result = "AND records: %s\nOR records: %s\nNOT records: %s" % (
            and_records,
            or_records,
            not_records,
        )
        return self._show_notification('Logical Operators', 'AND, OR, and NOT operators were tested.')

    def action_dot_notation_join(self):
        # Dot notation: parent_id.name field-ka parent-ka ayuu join ahaan u baarayaa.
        records = self.search([
            ('parent_id.name', 'ilike', 'web'),
        ])

        self.last_result = "Dot notation domain [('parent_id.name', 'ilike', 'web')]: %s" % records
        return self._show_notification('Dot Notation', '%s record(s) found by parent name.' % len(records))

    def _show_notification(self, title, message):
        # Helper method: button kasta wuxuu user-ka tusayaa notification gaaban.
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
