{
    'name': 'Customer Service Wallet',
    'version': '17.0.0.0',
    'category': 'Sales',
    'summary': 'Manage prepaid support packs and customer service wallets',
    'description': 'A module to manage service wallets for customers based on purchased support packs.',
    'depends': ['base', 'sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'wizard/log_support_wizard_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
