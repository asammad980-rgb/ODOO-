from odoo import models, fields

class Doctor(models.Model):
    _name = 'doctor.details'
    _description = 'doctor master'

    name = fields.Char(string='Doctor Name', required=True)
    gender = fields.Selection([
        ('male','Male'),
        ('female','Female'),
        ('others','Others')], string='Gender')
    date_of_birth = fields.Date(string='Date Of Birth')

#contact
    phone_number = fields.Char(string='Phone Number')
    email = fields.Char(string='Email')
    address = fields.Text(string='Address')
    state = fields.Char(string='State')
    pin_code = fields.Char(string='Pin Code')

    specialization = fields.Char(string='Specialization')
    department = fields.Char(string='Department')
    qualification = fields.Char(string='Qualification')

    head_of_department_ids = fields.One2many('department.details', 'head_of_department', string='Head of Department')

    department_ids = fields.Many2many('department.details', 'doctor_ids', string='Department')    


    
    