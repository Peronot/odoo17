# -*- coding: utf-8 -*-
{
    'name': 'Odoo Method Examples',
    'summary': 'Odoo ORM method tutorial examples',
    'description': """
Odoo ORM method tutorial examples.
    """,
    'author': 'My Company',
    'website': 'https://www.just.edu.so/',
    'category': 'Education',
    'version': '17.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/how_to_use_get_metadata_data.xml',
        'views/how_to_use_sorted.xml',
        'views/how_to_use_grouped.xml',
        'views/how_to_use_fields_get.xml',
        'views/how_to_use_get_metadata.xml',
        'views/how_to_migrate_odoo_17_module_to_odoo_18.xml',
        'views/how_to_use_search_fetch.xml',
    ],
    'application': True,
    'installable': True,
}
