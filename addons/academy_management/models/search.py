from odoo import fields, models
from odoo.exceptions import UserError


class SearchMethodLesson(models.Model):
    _name = 'academy_management.search.lesson'
    _description = 'Odoo Search Method Lesson'

    name = fields.Char(string="School Name", required=True)
    amount = fields.Float(string="Amount")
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
    keyword = fields.Char(string="Search Keyword", default="web")
    limit_number = fields.Integer(string="Limit", default=5)
    offset_number = fields.Integer(string="Offset", default=0)
    last_result = fields.Text(string="Last Result", readonly=True)
    note = fields.Text(string="Lesson Note")

    def action_create_sample_records(self):
        # Sample data ayuu abuurayaa si search() examples-ka loo tijaabiyo.
        sample_values = [
            {'name': 'Web School', 'amount': 150, 'phone': '111', 'email': 'web@example.com'},
            {'name': 'Odoo Academy', 'amount': 300, 'phone': '222', 'email': 'odoo@example.com'},
            {'name': 'Weblance Institute', 'amount': 500, 'phone': '333', 'email': 'weblance@example.com'},
            {'name': 'Draft School', 'amount': 80, 'phone': '444', 'email': 'draft@example.com'},
            {'name': 'Somali Web Academy', 'amount': 900, 'phone': '555', 'email': 'somali@example.com'},
        ]
        records = self.create(sample_values)

        self.last_result = "Sample records created: %s" % records

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Sample Records Created',
                'message': '%s sample records ayaa la abuuray.' % len(records),
                'type': 'success',
                'sticky': False,
            },
        }

    def action_search_all_records(self):
        # search([]) empty domain ayuu isticmaalaa, wuxuuna soo celinayaa all records.
        records = self.search([])

        print("All Records:", records)
        self.last_result = "All records found: %s\nCount: %s" % (records, len(records))

        return self._notify_search_result('All Records', '%s record(s) found.' % len(records))

    def action_search_by_domain(self):
        # Domain format-ku waa [('field_name', 'operator', value)].
        keyword = self.keyword or ''
        records = self.search([
            ('name', 'ilike', keyword),
        ])

        print("Domain Records:", records)
        self.last_result = "Domain: [('name', 'ilike', '%s')]\nRecords: %s\nCount: %s" % (
            keyword,
            records,
            len(records),
        )

        return self._notify_search_result('Domain Search', '%s matching record(s) found.' % len(records))

    def action_search_multiple_conditions(self):
        # Multiple domain conditions default ahaan AND ayay noqdaan.
        keyword = self.keyword or ''
        records = self.search([
            ('name', 'ilike', keyword),
            ('amount', '>', 100),
        ])

        self.last_result = (
            "Domain: name ilike '%s' AND amount > 100\nRecords: %s\nCount: %s"
            % (keyword, records, len(records))
        )

        return self._notify_search_result('Multiple Conditions', '%s record(s) found.' % len(records))

    def action_search_limit_offset_order(self):
        # limit wuxuu xaddidaa tirada records-ka, offset wuxuu skip-gareeyaa, order-na kala hormarin ayuu sameeyaa.
        limit = self.limit_number or 5
        offset = self.offset_number or 0
        records = self.search([], limit=limit, offset=offset, order='name desc')

        self.last_result = (
            "Search with limit=%s, offset=%s, order='name desc'\nRecords: %s\nNames: %s"
            % (limit, offset, records, records.mapped('name'))
        )

        return self._notify_search_result('Limit Offset Order', '%s record(s) returned.' % len(records))

    def action_search_count(self):
        # search_count() wuxuu soo celiyaa integer count, ma soo celiyo recordset.
        keyword = self.keyword or ''
        count = self.search_count([
            ('name', 'ilike', keyword),
        ])

        self.last_result = "search_count for keyword '%s': %s" % (keyword, count)

        return self._notify_search_result('Search Count', '%s matching record(s).' % count)

    def action_search_and_update(self):
        # Search result waa recordset; recordset-kaas waxaa lagu wici karaa write().
        keyword = self.keyword or ''
        records = self.search([
            ('name', 'ilike', keyword),
        ])

        if not records:
            raise UserError("No records found to update.")

        records.write({
            'amount': 500,
            'state': 'confirmed',
        })

        self.last_result = "Updated records: %s" % records

        return self._notify_search_result('Search And Update', '%s record(s) updated.' % len(records))

    def action_search_and_delete_draft(self):
        # Search result waa recordset; recordset-kaas waxaa lagu wici karaa unlink().
        draft_records = self.search([
            ('state', '=', 'draft'),
            ('id', '!=', self.id),
        ], limit=5)

        if not draft_records:
            raise UserError("No draft records found to delete.")

        deleted_count = len(draft_records)
        draft_records.unlink()

        self.last_result = "%s draft record(s) were deleted using search() + unlink()." % deleted_count

        return self._notify_search_result('Search And Delete', '%s draft record(s) deleted.' % deleted_count)

    def _notify_search_result(self, title, message):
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
