from odoo import fields, models


class SearchCountLesson(models.Model):
    _name = 'odoo.orm.search.count.lesson'
    _description = 'Odoo Search Count Method Lesson'

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")
    amount = fields.Float(string="Amount")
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
    count_limit = fields.Integer(string="Count Limit", default=10)
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample records ayaa loo abuurayaa si search_count() examples-ka loogu tijaabiyo.
        self.ensure_one()

        sample_records = self.create([
            {
                'name': 'Ahmed Student',
                'age': 20,
                'amount': 100,
                'active_student': True,
                'state': 'confirmed',
            },
            {
                'name': 'Ali Student',
                'age': 17,
                'amount': 0,
                'active_student': True,
                'state': 'draft',
            },
            {
                'name': 'Asha Student',
                'age': 25,
                'amount': 250,
                'active_student': False,
                'state': 'done',
            },
            {
                'name': 'Odoo Student',
                'age': 19,
                'amount': 500,
                'active_student': True,
                'state': 'confirmed',
            },
            {
                'name': 'Web Student',
                'age': 30,
                'amount': 0,
                'active_student': False,
                'state': 'draft',
            },
        ])

        self.last_result = "Sample records created: %s" % sample_records
        return self._show_notification('Samples Created', '%s sample records created.' % len(sample_records))

    def action_count_all_records(self):
        # search_count([]) empty domain ayuu isticmaalaa, wuxuuna soo celiyaa integer count.
        total_count = self.search_count([])

        self.last_result = "search_count([]) result: %s" % total_count
        return self._show_notification('All Records Count', 'Total records: %s' % total_count)

    def action_count_with_domain(self):
        # Domain filter: wuxuu tirinayaa records-ka ID-goodu ka weyn yahay 10.
        count = self.search_count([
            ('id', '>', 10),
        ])

        self.last_result = "Domain [('id', '>', 10)] count: %s" % count
        return self._show_notification('Domain Count', 'Records with ID > 10: %s' % count)

    def action_count_multiple_conditions(self):
        # Multiple conditions default ahaan AND ayay noqdaan.
        count = self.search_count([
            ('age', '>', 18),
            ('state', '=', 'confirmed'),
        ])

        self.last_result = "Domain age > 18 AND state = confirmed count: %s" % count
        return self._show_notification('Multiple Conditions Count', 'Matching records: %s' % count)

    def action_count_with_limit(self):
        # limit wuxuu count-ka ku xadidayaa ugu badnaan tirada la bixiyay.
        limit = self.count_limit or 10
        count = self.search_count([], limit=limit)

        self.last_result = "search_count([], limit=%s) result: %s" % (limit, count)
        return self._show_notification('Limited Count', 'Limited count result: %s' % count)

    def action_compare_search_and_search_count(self):
        # search() wuxuu soo celiyaa recordset, search_count() wuxuu soo celiyaa integer.
        domain = [('state', '=', 'confirmed')]
        records = self.search(domain)
        count = self.search_count(domain)

        self.last_result = (
            "Domain: [('state', '=', 'confirmed')]\n"
            "search() returns recordset: %s\n"
            "len(search()) result: %s\n"
            "search_count() returns integer: %s"
            % (records, len(records), count)
        )
        return self._show_notification('Search vs Search Count', 'search_count result: %s' % count)

    def action_business_counts(self):
        # Business examples: active students, draft records, employees/products tusaale ahaan model-kan ayaan ku matalaynaa.
        active_count = self.search_count([
            ('active_student', '=', True),
        ])
        draft_count = self.search_count([
            ('state', '=', 'draft'),
        ])
        confirmed_count = self.search_count([
            ('state', '=', 'confirmed'),
        ])
        zero_amount_count = self.search_count([
            ('amount', '=', 0),
        ])

        self.last_result = (
            "Active Students: %s\n"
            "Draft Records: %s\n"
            "Confirmed Records: %s\n"
            "Zero Amount Records: %s"
            % (active_count, draft_count, confirmed_count, zero_amount_count)
        )
        return self._show_notification('Business Counts', 'Business count examples were calculated.')

    def _show_notification(self, title, message):
        # Helper method: button kasta wuxuu user-ka tusayaa notification isku qaab ah.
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
