from odoo import models, fields, api

class Doctor(models.Model):
    _name = 'doctor.details'
    _description = 'doctor master'

    doctor_id = fields.Char(required=True, readonly=True, copy=False, default="New", string="Doctor_ID")
    name = fields.Char(string='Doctor Name', required=True)
    gender = fields.Selection([
        ('male','Male'),
        ('female','Female'),
        ('others','Others')], string='Gender')
    date_of_birth = fields.Date(string='Date Of Birth')
    active = fields.Boolean(string='Active', default=True)

#contact
    phone_number = fields.Char(string='Phone Number')
    email = fields.Char(string='Email')
    address = fields.Text(string='Address')
    state = fields.Char(string='State')
    pin_code = fields.Char(string='Pin Code')

    specialization = fields.Char(string='Specialization')
    qualification = fields.Char(string='Qualification')

    head_of_department_ids = fields.One2many('department.details', 'head_of_department', string='Head of Department')

    department_ids = fields.Many2many('department.details', 'doctor_ids', string='Department')   

    _sql_constraints = [
    ('patient_id_unique', 'unique(patient_id)', 'Patient ID must be unique!')
    ]

    @api.model_create_multi
    def create(self, vals_list) :
        for vals in vals_list :
            if vals.get('doctor_id', 'New') == 'New':
                vals['doctor_id'] = self.env['ir.sequence'].next_by_code('doctor.details') or 'New'
            return super(Doctor, self).create(vals_list)
            