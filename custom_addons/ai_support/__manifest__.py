{
    'name': 'AI Support',
    'version': '1.0',
    'summary': 'AI customer support assistant with human handoff',
    'category': 'Productivity',
    'depends': ['base_setup', 'mail', 'hr', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/ai_support_views.xml',
        'views/res_config_settings_views.xml',
        'views/website_templates.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
