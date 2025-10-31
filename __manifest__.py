{
    'name': 'Task Manager Pro',
    'version': '1.0',
    'category': 'Productivity',
    'summary': 'Quản lý công việc nâng cao',
    'sequence': 10,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'views/task_views.xml',
        'views/task_menu.xml',
    ],
    'installable': True,
    'application': True,
}
