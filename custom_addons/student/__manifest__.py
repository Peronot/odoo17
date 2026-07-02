# -*- coding: utf-8 -*-
{
    'name': 'Student',
    'version': '17.0.1.0.0',
    'summary': 'Manage student records',
    'description': 'Simple student management module.',
    'category': 'Education',
    'author': 'Odoo',
    'website': 'https://www.odoo.com',
    'depends': ['base', 'mail', 'account'],
    'data': [
        'data/ir_sequence_data.xml',
        'security/ir.model.access.csv',
        'views/student_view.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
