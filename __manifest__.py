{
    'name': 'Hospital Management System',
    'author' : 'SAMMED',
    'license' : 'LGPL-3',
    'version' : '1.2',
    'category' : 'Hospital',
    'depends' : ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/patient_views.xml',
        'views/doctor_views.xml',
        'views/department_views.xml'
    ],
    'application' : True,
    'installable' : True
}