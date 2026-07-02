# -*- coding: utf-8 -*-

from odoo import fields, models


class HospitalNameTableDemo(models.Model):
    _name = "hospital.name.table.demo"
    _description = "Hospital _name and _table Demo"
    _table = "hospital_name_table_lesson"

    name = fields.Char(default="_name and _table Lesson", required=True)
    odoo_model_name = fields.Char(
        default="hospital.name.table.demo",
        readonly=True,
        help="This is the model name used by the Odoo ORM.",
    )
    default_table_name = fields.Char(
        default="hospital_name_table_demo",
        readonly=True,
        help="This is the table name Odoo would create from _name if _table was not set.",
    )
    custom_table_name = fields.Char(
        default="hospital_name_table_lesson",
        readonly=True,
        help="This is the real PostgreSQL table name because _table overrides the default.",
    )
    orm_example = fields.Text(
        default="self.env['hospital.name.table.demo'].search([])",
        readonly=True,
    )
    sql_example = fields.Text(
        default="SELECT * FROM hospital_name_table_lesson;",
        readonly=True,
    )
    wrong_orm_example = fields.Text(
        default="self.env['hospital_name_table_lesson'].search([])",
        readonly=True,
    )
    wrong_sql_example = fields.Text(
        default="SELECT * FROM hospital.name.table.demo;",
        readonly=True,
    )
    lesson_note = fields.Text(
        default=(
            "_name wuxuu qeexaa magaca model-ka gudaha Odoo ORM. "
            "_table wuxuu qeexaa magaca PostgreSQL table-ka. "
            "ORM queries waxay isticmaalaan _name, raw SQL queries-na waxay isticmaalaan _table."
        ),
        readonly=True,
    )
    best_practices = fields.Text(
        default=(
            "1. Isticmaal _name si aad u qeexdo model identity-ga Odoo.\n"
            "2. Isticmaal _table kaliya marka aad rabto custom table name.\n"
            "3. ORM mar walba wuxuu isticmaalaa _name.\n"
            "4. SQL mar walba wuxuu isticmaalaa table name-ka PostgreSQL.\n"
            "5. Ha gelin dot (.) gudaha _table; isticmaal underscore (_).\n"
            "6. Haddii aad beddeleyso _table kadib records hore, samee migration plan."
        ),
        readonly=True,
    )

    def action_show_name_table_summary(self):
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": "_name and _table",
                "message": "ORM: hospital.name.table.demo | SQL table: hospital_name_table_lesson",
                "type": "success",
                "sticky": False,
            },
        }
