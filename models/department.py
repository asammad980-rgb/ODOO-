from odoo import fields  ,models

class Department(models.Model):
    _name = 'department.details'
    _description = 'Department master'
    name = fields.Char(string = 'Department Name', required = True)
    description = fields.Text(string = 'Description')
    head_of_department = fields.Many2one ('doctor.details', string = 'Head of Department')     
    doctor_ids = fields.Many2many('doctor.details', 'department_ids', string = 'Doctor')   
    available_beds = fields.Integer(string = 'Available Beds')