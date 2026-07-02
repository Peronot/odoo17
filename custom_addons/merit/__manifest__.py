
{
    'name': 'Merit',
    'version': '17.0.1.0.0',
    'summary': 'Manage Merit Advisory records',
    'description': 'Simple Merit Advisory management module.',
    'category': 'Services',
    'author': 'Merit Advisory',
    'website': 'https://meritadvisory.so',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        # 'views/student_views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
