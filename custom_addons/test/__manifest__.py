# -*- coding: utf-8 -*-

{
    'name': 'Test',
    'summary': 'Test module for Odoo practice',
    'description': """
        This is a practice module for Odoo 17.
    """,

    'author': 'My Company',
    'website': 'https://www.yourcompany.com',
    'category': 'Uncategorized',
    'version': '17.0.1.0.0',
    'license': 'LGPL-3',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],

    'demo': [
        'demo/demo.xml',
    ],

    'application': True,
    'installable': True,
}
