from pprint import pformat

from odoo import fields, models


class ReadGroupLesson(models.Model):
    _name = 'odoo.orm.read.group.lesson'
    _description = 'Odoo Read Group Method Lesson'

    name = fields.Char(string="Student Name", required=True)
    school_id = fields.Many2one('odoo.orm.read.school', string="School")
    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string="Gender",
    )
    amount = fields.Float(string="Amount")
    score = fields.Float(string="Score")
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
        # Sample records ayaa loo abuurayaa si read_group() examples-ka loogu tijaabiyo.
        self.ensure_one()

        school_a = self.env['odoo.orm.read.school'].create({
            'name': 'ABC School',
            'code': 'ABC-RG',
        })
        school_b = self.env['odoo.orm.read.school'].create({
            'name': 'XYZ School',
            'code': 'XYZ-RG',
        })
        school_c = self.env['odoo.orm.read.school'].create({
            'name': 'Web Academy',
            'code': 'WEB-RG',
        })

        records = self.create([
            {
                'name': 'Ahmed',
                'school_id': school_a.id,
                'gender': 'male',
                'amount': 100,
                'score': 70,
                'state': 'confirmed',
            },
            {
                'name': 'Ali',
                'school_id': school_a.id,
                'gender': 'male',
                'amount': 200,
                'score': 80,
                'state': 'confirmed',
            },
            {
                'name': 'Asha',
                'school_id': school_a.id,
                'gender': 'female',
                'amount': 150,
                'score': 95,
                'state': 'done',
            },
            {
                'name': 'Fatima',
                'school_id': school_b.id,
                'gender': 'female',
                'amount': 300,
                'score': 88,
                'state': 'confirmed',
            },
            {
                'name': 'Omar',
                'school_id': school_b.id,
                'gender': 'male',
                'amount': 50,
                'score': 60,
                'state': 'draft',
            },
            {
                'name': 'Hodan',
                'school_id': school_c.id,
                'gender': 'female',
                'amount': 500,
                'score': 92,
                'state': 'done',
            },
        ])

        self.last_result = pformat({
            'created_schools': school_a | school_b | school_c,
            'created_students': records,
        })
        return self._show_notification('Samples Created', '%s sample records created.' % len(records))

    def action_group_by_school_count(self):
        # read_group() wuxuu soo celiyaa list of dictionaries oo grouped data ah.
        result = self.read_group(
            domain=[],
            fields=['school_id'],
            groupby=['school_id'],
        )

        self.last_result = pformat(result)
        return self._show_notification('Group By School', 'Students were grouped by school.')

    def action_domain_group_male_students(self):
        # Domain filter: halkan waxaan tirinaynaa male students oo school ahaan loo group-gareeyay.
        result = self.read_group(
            domain=[('gender', '=', 'male')],
            fields=['school_id'],
            groupby=['school_id'],
        )

        self.last_result = pformat(result)
        return self._show_notification('Male Students Count', 'Male students were grouped by school.')

    def action_sum_by_school(self):
        # SUM aggregation: amount total ayaa school kasta loo xisaabinayaa.
        result = self.read_group(
            domain=[],
            fields=['school_id', 'amount:sum'],
            groupby=['school_id'],
        )

        self.last_result = pformat(result)
        return self._show_notification('Sum By School', 'Amount sum was calculated by school.')

    def action_average_by_school(self):
        # AVG aggregation: score average ayaa school kasta loo xisaabinayaa.
        result = self.read_group(
            domain=[],
            fields=['school_id', 'score:avg'],
            groupby=['school_id'],
        )

        self.last_result = pformat(result)
        return self._show_notification('Average By School', 'Average score was calculated by school.')

    def action_max_min_by_school(self):
        # MAX iyo MIN aggregations: amount max iyo min ayaa school kasta loo xisaabinayaa.
        result = self.read_group(
            domain=[],
            fields=['school_id', 'amount:max', 'amount:min'],
            groupby=['school_id'],
        )

        self.last_result = pformat(result)
        return self._show_notification('Max Min By School', 'Max and min amount were calculated by school.')

    def action_multiple_group_lazy_true(self):
        # lazy=True waa default; groupby badan marka la isticmaalo, level-ka hore ayuu inta badan soo celiyaa.
        result = self.read_group(
            domain=[],
            fields=['school_id', 'gender'],
            groupby=['school_id', 'gender'],
            lazy=True,
        )

        self.last_result = pformat({
            'lazy': True,
            'result': result,
        })
        return self._show_notification('Lazy True', 'Multiple groupby was tested with lazy=True.')

    def action_multiple_group_lazy_false(self):
        # lazy=False wuxuu soo celiyaa grouping faahfaahsan oo school iyo gender labadaba ah.
        result = self.read_group(
            domain=[],
            fields=['school_id', 'gender'],
            groupby=['school_id', 'gender'],
            lazy=False,
        )

        self.last_result = pformat({
            'lazy': False,
            'result': result,
        })
        return self._show_notification('Lazy False', 'Full multiple groupby was returned.')

    def action_order_limit_offset(self):
        # orderby, limit, iyo offset waxay ka caawinayaan dashboard/pagination reports.
        result = self.read_group(
            domain=[],
            fields=['school_id', 'amount:sum'],
            groupby=['school_id'],
            orderby='school_id',
            limit=2,
            offset=0,
        )

        self.last_result = pformat(result)
        return self._show_notification('Order Limit Offset', 'Grouped data was ordered and limited.')

    def action_compare_read_and_read_group(self):
        # read() wuxuu soo celiyaa detailed records; read_group() wuxuu soo celiyaa summary analytics.
        records = self.search([], limit=5)
        read_data = records.read(['name', 'school_id', 'amount', 'score'])
        group_data = self.read_group([], ['school_id', 'amount:sum'], ['school_id'])

        self.last_result = pformat({
            'read_output_detailed_records': read_data,
            'read_group_output_summary': group_data,
        })
        return self._show_notification('Read vs Read Group', 'Detailed data and grouped data were compared.')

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
