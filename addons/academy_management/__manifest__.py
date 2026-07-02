
{
    'name': "Academy Management",

    'summary': "Manage academy students",

    'description': """
Manage academy student records.
    """,

    'author': "My Company",
    'website': "siis cadde.com",


    'category': 'Uncategorized',
    'version': '1.0',
    'license': 'LGPL-3',


    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/create.xml',
        'views/custom_method.xml',
        'views/write.xml',
        'views/copy.xml',
        'views/unlink.xml',
        'views/exists.xml',
        'views/search.xml',
        'views/templates.xml',
    ],
  'installable': True,
  'application': True,

    'demo': [
        'demo/demo.xml',
    ],
}
