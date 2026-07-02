# -*- coding: utf-8 -*-

from odoo import fields, models
from odoo.fields import Command


class MeritTechCreateSpecial(models.Model):
    _name = 'merit.tech.create.special'
    _description = 'Merit Tech Create Special'

    name = fields.Char(required=True)
    line_ids = fields.One2many(
        'merit.tech.create.special.line',
        'special_id',
        string='Child Lines',
    )
    tag_ids = fields.Many2many(
        'merit.tech.create.special.tag',
        'merit_tech_special_tag_rel',
        'special_id',
        'tag_id',
        string='Tags',
    )

    def action_create_with_command_create(self):
        # Create lesson: Command.create(vals) creates new child records.
        record = self.create({
            'name': 'Parent Created With Command.create',
            'line_ids': [
                Command.create({
                    'name': 'Child Line 1',
                    'age': 20,
                }),
                Command.create({
                    'name': 'Child Line 2',
                    'age': 21,
                }),
            ],
            'tag_ids': [
                Command.create({
                    'name': 'Vendor',
                }),
                Command.create({
                    'name': 'Customer',
                }),
            ],
        })
        return record._get_form_action()

    def action_create_with_old_tuple(self):
        # Create lesson: (0, 0, vals) is the old syntax for creating child records.
        record = self.create({
            'name': 'Parent Created With (0, 0, vals)',
            'line_ids': [
                (0, 0, {
                    'name': 'Child Line 1',
                    'age': 20,
                }),
                (0, 0, {
                    'name': 'Child Line 2',
                    'age': 21,
                }),
            ],
            'tag_ids': [
                (0, 0, {
                    'name': 'Vendor',
                }),
                (0, 0, {
                    'name': 'Customer',
                }),
            ],
        })
        return record._get_form_action()

    def action_update_with_command_update(self):
        self.ensure_one()
        first_line = self._get_first_child_line()
        if not first_line:
            return self._get_missing_line_notification()

        # Update lesson: Command.update(id, vals) updates an existing child record.
        self.write({
            'name': 'Parent Updated With Command.update',
            'line_ids': [
                Command.update(first_line.id, {
                    'name': 'Updated Child Line With Command.update',
                    'age': 30,
                }),
            ],
        })
        return self._get_form_action()

    def action_update_with_old_tuple(self):
        self.ensure_one()
        first_line = self._get_first_child_line()
        if not first_line:
            return self._get_missing_line_notification()

        # Update lesson: (1, id, vals) is the old syntax for updating child records.
        self.write({
            'name': 'Parent Updated With (1, id, vals)',
            'line_ids': [
                (1, first_line.id, {
                    'name': 'Updated Child Line With (1, id, vals)',
                    'age': 35,
                }),
            ],
        })
        return self._get_form_action()

    def action_delete_with_command_delete(self):
        self.ensure_one()
        first_line = self._get_first_child_line()
        if not first_line:
            return self._get_missing_line_notification('Delete Special')

        # Delete lesson: Command.delete(id) permanently deletes an existing child record.
        self.write({
            'name': 'Parent Deleted Child With Command.delete',
            'line_ids': [
                Command.delete(first_line.id),
            ],
        })
        return self._get_form_action()

    def action_delete_with_old_tuple(self):
        self.ensure_one()
        first_line = self._get_first_child_line()
        if not first_line:
            return self._get_missing_line_notification('Delete Special')

        # Delete lesson: (2, id) is the old syntax for permanently deleting child records.
        self.write({
            'name': 'Parent Deleted Child With (2, id)',
            'line_ids': [
                (2, first_line.id),
            ],
        })
        return self._get_form_action()

    def action_unlink_with_command_unlink(self):
        self.ensure_one()
        first_tag = self._get_first_tag()
        if not first_tag:
            return self._get_missing_relation_notification('Unlink Special')

        # Unlink lesson: Command.unlink(id) removes only the Many2many relation.
        # The tag record stays in the database.
        self.write({
            'name': 'Parent Unlinked Tag With Command.unlink',
            'tag_ids': [
                Command.unlink(first_tag.id),
            ],
        })
        return self._get_form_action()

    def action_unlink_with_old_tuple(self):
        self.ensure_one()
        first_tag = self._get_first_tag()
        if not first_tag:
            return self._get_missing_relation_notification('Unlink Special')

        # Unlink lesson: (3, id) is the old syntax for removing only the relation.
        # The tag record stays in the database.
        self.write({
            'name': 'Parent Unlinked Tag With (3, id)',
            'tag_ids': [
                (3, first_tag.id),
            ],
        })
        return self._get_form_action()

    def action_link_with_command_link(self):
        self.ensure_one()
        tag = self._get_first_unlinked_tag()
        if not tag:
            return self._get_missing_available_tag_notification('Link Special')

        # Link lesson: Command.link(id) links an existing tag to this record.
        # It does not create a new tag and it does not remove existing tags.
        self.write({
            'name': 'Parent Linked Tag With Command.link',
            'tag_ids': [
                Command.link(tag.id),
            ],
        })
        return self._get_form_action()

    def action_link_with_old_tuple(self):
        self.ensure_one()
        tag = self._get_first_unlinked_tag()
        if not tag:
            return self._get_missing_available_tag_notification('Link Special')

        # Link lesson: (4, id) is the old syntax for linking an existing tag.
        # It adds the relation only; it does not create a new database record.
        self.write({
            'name': 'Parent Linked Tag With (4, id)',
            'tag_ids': [
                (4, tag.id),
            ],
        })
        return self._get_form_action()

    def action_clear_with_command_clear(self):
        self.ensure_one()
        if not self.tag_ids:
            return self._get_missing_relation_notification('Clear Special')

        # Clear lesson: Command.clear() removes all Many2many relations from the field.
        # It does not delete the tag records from the database.
        self.write({
            'name': 'Parent Cleared Tags With Command.clear',
            'tag_ids': [
                Command.clear(),
            ],
        })
        return self._get_form_action()

    def action_clear_with_old_tuple(self):
        self.ensure_one()
        if not self.tag_ids:
            return self._get_missing_relation_notification('Clear Special')

        # Clear lesson: (5, 0, 0) is the old syntax for clearing all relations.
        # It empties the field only; tag records stay in the database.
        self.write({
            'name': 'Parent Cleared Tags With (5, 0, 0)',
            'tag_ids': [
                (5, 0, 0),
            ],
        })
        return self._get_form_action()

    def action_set_with_command_set(self):
        self.ensure_one()
        tags = self._get_tags_for_set()
        if not tags:
            return self._get_missing_available_tag_notification('Set Special')

        # Set lesson: Command.set([ids]) replaces all current Many2many relations.
        # It first removes old tag relations, then links only the IDs in this list.
        self.write({
            'name': 'Parent Set Tags With Command.set',
            'tag_ids': [
                Command.set(tags.ids),
            ],
        })
        return self._get_form_action()

    def action_set_with_old_tuple(self):
        self.ensure_one()
        tags = self._get_tags_for_set()
        if not tags:
            return self._get_missing_available_tag_notification('Set Special')

        # Set lesson: (6, 0, [ids]) is the old syntax for replacing all relations.
        # The third value must be a list of existing tag IDs.
        self.write({
            'name': 'Parent Set Tags With (6, 0, ids)',
            'tag_ids': [
                (6, 0, tags.ids),
            ],
        })
        return self._get_form_action()

    def _get_first_child_line(self):
        self.ensure_one()
        return self.line_ids[:1]

    def _get_first_tag(self):
        self.ensure_one()
        return self.tag_ids[:1]

    def _get_first_unlinked_tag(self):
        self.ensure_one()
        linked_tag_ids = self.tag_ids.ids
        domain = [('id', 'not in', linked_tag_ids)] if linked_tag_ids else []
        return self.env['merit.tech.create.special.tag'].search(domain, limit=1)

    def _get_tags_for_set(self):
        return self.env['merit.tech.create.special.tag'].search([], limit=2)

    def _get_missing_line_notification(self, title='Update Special'):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': 'Create at least one child line before using this Special Command.',
                'type': 'warning',
                'sticky': False,
            },
        }

    def _get_missing_relation_notification(self, title):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': 'Add at least one tag before using Unlink Special Command.',
                'type': 'warning',
                'sticky': False,
            },
        }

    def _get_missing_available_tag_notification(self, title):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': title,
                'message': 'Register a student first so there is an existing tag to link.',
                'type': 'warning',
                'sticky': False,
            },
        }

    def _get_form_action(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Special',
            'res_model': self._name,
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }


class MeritTechCreateSpecialLine(models.Model):
    _name = 'merit.tech.create.special.line'
    _description = 'Merit Tech Create Special Line'

    special_id = fields.Many2one(
        'merit.tech.create.special',
        string='Parent',
        required=True,
        ondelete='cascade',
    )
    name = fields.Char(required=True)
    age = fields.Integer()


class MeritTechCreateSpecialTag(models.Model):
    _name = 'merit.tech.create.special.tag'
    _description = 'Merit Tech Create Special Tag'

    name = fields.Char(required=True)
