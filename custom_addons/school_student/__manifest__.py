# -*- coding: utf-8 -*-
{
    'name': 'School Student Connector',
    'version': '17.0.1.0.0',
    'summary': 'Connect school and student modules',
    'description': 'Auto-installed connector between School and Student.',
    'category': 'Education',
    'author': 'Odoo',
    'website': 'https://www.odoo.com',
    'depends': ['school', 'student'],
    'auto_install': True,
    'data': [
        'views/student_school_view.xml',
    ],
    'application': False,
    'installable': True,
    'license': 'LGPL-3',
}
