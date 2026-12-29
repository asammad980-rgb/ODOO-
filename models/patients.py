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
    blood_group = fields.Selection([
        ('a+','A+'),
        ('a-','A-'),
        ('b+','B+'),
        ('b-','B-'),
        ('ab+','AB+'),
        ('ab-','AB-'),
        ('o+','O+'),
        ('o-','O-')], string = 'Blood Group')
    address = fields.Text(string='Address')
    phone_number = fields.Char(string='Phone Number')
    email = fields.Char(string= 'Email')
    emergency_name = fields.Char(string='Emergency Contact Name')
    emergency_contact = fields.Char(string='Emergency Contact Number')
    