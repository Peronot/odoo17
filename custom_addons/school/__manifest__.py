# -*- coding: utf-8 -*-
{
    'name': 'School',
    'version': '17.0.1.0.0',
    'summary': 'Manage school records',
    'description': 'Simple school management module.',
    'category': 'Education',
    'author': 'Odoo',
    'website': 'https://www.just.edu.so/',
    'depends': ['student'],
    'data': [
        'security/ir.model.access.csv',
        'views/school_view.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
