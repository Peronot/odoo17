# -*- coding: utf-8 -*-
{
    'name': 'Sale Student',
    'version': '17.0.1.0.0',
    'summary': 'Example module with multiple auto-install dependencies',
    'description': 'Auto-installed when Student and School Student Connector are installed.',
    'category': 'Education',
    'author': 'Odoo',
    'website': 'https://www.odoo.com',
    'depends': ['student', 'school_student'],
    'auto_install': True,
    'application': False,
    'installable': True,
    'license': 'LGPL-3',
}
