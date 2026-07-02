# -*- coding: utf-8 -*-
{
    'name': "Jamhuriyo",

    'summary': "Create records using XML data loading",

    'description': """
Practice module for creating Odoo records from an XML data file.
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],
    'application': True,
    'installable': True,

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'data/res.partner.category.csv',
        'data/res.partner.csv',
        'data/jamhuriyo.xml',
        'views/views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
