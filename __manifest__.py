{
    'name': 'Hospital Management System',
    'author' : 'SAMMED',
    'license' : 'LGPL-3',
    'version' : '1.2',
    'category' : 'Hospital',
    'depends' : ['base','account'],
    'data': [
        'security/ir.model.access.csv',
        'data/patient_sequence.xml',
        'data/doctor_sequence.xml',
        'views/patient_views.xml',
        'views/doctor_views.xml',
        'views/department_views.xml',
        'views/appointment_views.xml'
    ],
    'application' : True,
    'installable' : True
}