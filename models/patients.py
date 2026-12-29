from odoo import fields ,models

class Patient(models.Model):
    _name = 'patient.details'
    _description = 'patient master'

    patient_name = fields.Char(string='Patient Name', required=True)
    date_of_birth = fields.Date(string='Date of Birth')
    gender = fields.Selection([
        ('male','Male'),
        ('female','Female'),
        ('other','Other')
        ], string='Gender')
    