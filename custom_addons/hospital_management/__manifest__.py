# -*- coding: utf-8 -*-
{
    'name': "hospital_management",

    'summary': "Hospital Management custom logging tutorial",
    'license': 'LGPL-3',
    'description': """
Hospital Management module used to practice custom logs in Odoo 17.
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/auto_fields.xml',
        'views/name_and_table.xml',
        'views/Readonly.xml',
        'views/invisible_demo_views.xml',
        'views/required_demo_views.xml',
    ],
    'application': True,
    'installable': True,
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
