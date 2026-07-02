# -*- coding: utf-8 -*-

from html import escape

from odoo import api, fields, models


class OdooMethodMigrationLesson(models.Model):
    _name = 'odoo.method.migration.lesson'
    _description = 'How to Migrate Odoo 17 Module to Odoo 18'

    name = fields.Char(
        string='Lesson Title',
        required=True,
        default='How to Migrate Odoo 17 Module to Odoo 18',
    )
    last_result = fields.Text(string='Last Result', readonly=True)
    output_html = fields.Html(
        string='Output',
        compute='_compute_output_html',
        readonly=True,
        sanitize=False,
    )
    note = fields.Text(string='Lesson Note')

    @api.depends('last_result')
    def _compute_output_html(self):
        for lesson in self:
            output = escape(lesson.last_result or '')
            lesson.output_html = (
                '<div style="width: 100%; display: block;">'
                '<div style="font-size: 22px; margin-bottom: 16px;">Output:</div>'
                '<pre style="'
                'display: block;'
                'width: 100%;'
                'max-width: 100%;'
                'box-sizing: border-box;'
                'background: #f7f7f7;'
                'border: 1px solid #e5e5e5;'
                'border-radius: 24px;'
                'padding: 24px;'
                'white-space: pre-wrap;'
                'overflow-wrap: break-word;'
                'overflow-x: auto;'
                'font-family: monospace;'
                'font-size: 15px;'
                'line-height: 1.6;'
                'color: #111;'
                '">'
                + output +
                '</pre>'
                '</div>'
            )

    def action_manifest_version(self):
        self.ensure_one()

        self.last_result = (
            'Step 1: Check Manifest File\n\n'
            'Odoo module kasta wuxuu leeyahay:\n'
            '__manifest__.py\n\n'
            'Odoo 17 example:\n'
            "{'version': '17.0'}\n\n"
            'Correct for Odoo 18:\n'
            "{'version': '18.0'}\n\n"
            'Alternative generic version:\n'
            "{'version': '1.0'}\n\n"
            'Common Error:\n'
            'ValueError: invalid manifest\n\n'
            'Reason:\n'
            'Manifest-ka module-ka wuxuu ku qoran yahay Odoo 17 version.\n\n'
            'Solution:\n'
            "Update garee version-ka: '18.0'"
        )
        return self._show_notification('Manifest Version', 'Manifest version migration step shown.')

    def action_tree_to_list(self):
        self.ensure_one()

        self.last_result = (
            'Step 2: Tree View Changed to List View\n\n'
            'Odoo 17:\n'
            '<tree string="Students">\n'
            '    <field name="name"/>\n'
            '</tree>\n\n'
            'Odoo 18:\n'
            '<list string="Students">\n'
            '    <field name="name"/>\n'
            '</list>\n\n'
            'Common Error:\n'
            'ValueError: Wrong value for ir.ui.view type: tree\n\n'
            'Reason:\n'
            'Odoo 18 ma aqbalayo view type tree.\n\n'
            'Solution:\n'
            'Ku beddel <tree> inuu noqdo <list>.'
        )
        return self._show_notification('Tree to List', 'Tree to list migration step shown.')

    def action_upgrade_code_command(self):
        self.ensure_one()

        self.last_result = (
            'Step 3: Use upgrade_code CLI Command\n\n'
            'Basic Command:\n'
            'python odoo-bin upgrade_code \\\n'
            '    --addons-path=/path/to/custom_addons \\\n'
            '    --from=17.0\n\n'
            'Example:\n'
            'python odoo-bin upgrade_code \\\n'
            '    --addons-path=/home/mohamed/odoo18/custom_addons \\\n'
            '    --from=17.0\n\n'
            'If migrating from Odoo 16:\n'
            'python odoo-bin upgrade_code \\\n'
            '    --addons-path=/home/mohamed/odoo18/custom_addons \\\n'
            '    --from=16.0\n\n'
            'Important Parameters:\n'
            'upgrade_code = CLI command-ka migration-ka\n'
            '--addons-path = Path-ka custom modules\n'
            '--from = Version-ka aad ka migrate gareyneyso\n\n'
            'Error: Missing --from\n'
            'one of the arguments --from is required'
        )
        return self._show_notification('upgrade_code', 'upgrade_code command shown.')

    def action_addons_path_config(self):
        self.ensure_one()

        self.last_result = (
            'Step 4: Update Configuration File\n\n'
            'Config file-kaaga waa inuu leeyahay addons path sax ah.\n\n'
            'Example:\n'
            'addons_path = /home/mohamed/odoo18/addons,/home/mohamed/odoo18/custom_addons\n\n'
            'Common Mistake:\n'
            'addons_path = /home/mohamed/odoo18/custom_addons_17\n\n'
            'Laakiin folder-ka cusub waa:\n'
            'custom_addons\n\n'
            'Correct:\n'
            'addons_path = /home/mohamed/odoo18/custom_addons\n\n'
            'Haddii folder-ka aad beddesho, config file-ka sidoo kale update garee.'
        )
        return self._show_notification('Addons Path', 'Addons path configuration step shown.')

    def action_restart_and_upgrade(self):
        self.ensure_one()

        self.last_result = (
            'Step 5: Restart Odoo 18 Server\n\n'
            'python odoo-bin -c web_lance.config\n\n'
            'Ama haddii environment-ka active yahay:\n'
            './odoo-bin -c web_lance.config\n\n'
            'Step 6: Upgrade or Install Module\n\n'
            'Apps -> Update Apps List -> Search Module -> Activate / Upgrade\n\n'
            'Haddii migration-ku sax yahay, module-ku wuu install ama upgrade gareysmayaa.'
        )
        return self._show_notification('Restart and Upgrade', 'Restart and module upgrade steps shown.')

    def action_migration_checklist(self):
        self.ensure_one()

        self.last_result = (
            'Migration Checklist:\n\n'
            '1. Update manifest version          Required\n'
            '2. Convert tree to list             Required\n'
            '3. Run upgrade_code                 Recommended\n'
            '4. Update addons_path               Required\n'
            '5. Restart Odoo                     Required\n'
            '6. Upgrade module                   Required\n'
            '7. Test views and menus             Required\n\n'
            'Odoo 17 vs Odoo 18 View Change:\n'
            'Odoo 17: tree / <tree>\n'
            'Odoo 18: list / <list>'
        )
        return self._show_notification('Migration Checklist', 'Migration checklist shown.')

    def action_common_errors(self):
        self.ensure_one()

        self.last_result = (
            'Common Migration Problems:\n\n'
            '1. Invalid Manifest\n'
            'Error:\n'
            'invalid manifest\n'
            'Fix:\n'
            "{'version': '18.0'}\n\n"
            '2. Tree View Error\n'
            'Error:\n'
            'Wrong value for ir.ui.view type: tree\n'
            'Fix:\n'
            '<list>\n\n'
            '3. Addons Path Error\n'
            'Error:\n'
            'module not found\n'
            'Fix:\n'
            'addons_path = correct_custom_addons_path'
        )
        return self._show_notification('Common Errors', 'Common migration errors shown.')

    def action_key_takeaways(self):
        self.ensure_one()

        self.last_result = (
            'Key Takeaways:\n'
            '- Manifest version ku beddel 18.0.\n'
            '- Odoo 18 views: <tree> ku beddel <list>.\n'
            '- Isticmaal upgrade_code si automatic migration loo caawiyo.\n'
            '- Hubi addons_path config file-ka.\n'
            '- Restart Odoo kadib migration.\n'
            '- Apps list update garee, kadib install ama upgrade module-ka.\n'
            '- Test garee views, menus, access rights, iyo data files.\n\n'
            'Main Command:\n'
            'python odoo-bin upgrade_code \\\n'
            '    --addons-path=/path/to/custom_addons \\\n'
            '    --from=17.0'
        )
        return self._show_notification('Key Takeaways', 'Migration key points shown.')

    def _show_notification(self, title, message):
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
