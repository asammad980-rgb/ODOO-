from odoo import fields ,models, api

class Patient(models.Model):
    _name = 'patient.details'
    _description = 'patient master'

    patient_id = fields.Char(required=True, copy=False, readonly=True, default='New',string='Patient ID')
    name = fields.Many2one('res.partner', ondelete='cascade', string='Patient Name', required=True)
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
    partner_id = fields.Many2one('res.partner', string='Patient Contact')

    _sql_constraints = [
    ('patient_id_unique', 'unique(patient_id)', 'Patient ID must be unique!')
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('patient_id', 'New') == 'New':
                vals['patient_id'] = self.env['ir.sequence'].next_by_code('patient.details') or 'New'
            return super(Patient, self).create(vals_list)











    