from odoo import fields  ,models

class Department(models.Model):
    _name = 'department.details'
    _description = 'Department master'

    department_name = fields.Char(string = 'Department Name', required = True)
    description = fields.Text(string = 'Description')
    head_of_department = fields.Many2one ('doctor.details', string = 'Head of Department')        