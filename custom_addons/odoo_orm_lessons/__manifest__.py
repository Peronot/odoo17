# -*- coding: utf-8 -*-
{
    'name': 'Odoo ORM Lessons',
    'summary': 'Odoo ORM tutorial lessons',
    'description': """
Odoo ORM lessons for search domains, search_count, read, read_group,
search_read, name_create, default_get, _name_search, get_view,
ensure_one, filtered, and mapped.
    """,
    'author': 'My Company',
    'website': 'siis cadde.com',
    'category': 'Education',
    'version': '1.0',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/search_domain_operators.xml',
        'views/search_count.xml',
        'views/read.xml',
        'views/read_group.xml',
        'views/search_read.xml',
        'views/name_create.xml',
        'views/default_get.xml',
        'views/name_search.xml',
        'views/get_view.xml',
        'views/ensure_one.xml',
        'views/filtered.xml',
        'views/mapped.xml',
    ],
    'installable': True,
    'application': True,
}
