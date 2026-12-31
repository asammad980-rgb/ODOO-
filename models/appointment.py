from odoo import models, fields

class Appointment(models.Model) :
    _name = 'appointment.details'
    _description = 'booking master'

    name=fields.Char(string='Patient Name', required=True)
    doctor=fields.Many2one('doctor.details', string='Doctor', required=True)
    department=fields.Many2one('department.details', string='department', required=True)
    appointment_date=fields.Date(string='Appointment Date', required=True)
    status=fields.Boolean(string='Active', required=True)
    payment_status=fields.Selection([
        ('paid','Paid'),
        ('unpaid','Unpaid')
    ] , string='Payment Status', required=True)
    date_of_birth=fields.Date(string='Date of Birth')
    gender=fields.Selection([
        ('male','Male'),
        ('female','Female'),
        ('others','Others')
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
    state = fields.Selection([
        ('draft','Draft'),
        ('confirm','Confirm'),
        ('ongoing','Ongoing'),
        ('done','Done'),
        ('cancel','Cancel')
    ], default="draft")  

    def action_confirm(self) :
        for rec in self :
            rec.state ="confirm"

    def action_ongoing(self) :
        for rec in self :
            rec.state = "ongoing"

    def action_done(self) :
        for rec in self :
            rec.state = "done"

    def action_cancel(self) :
        for rec in self :
            rec.state = "cancel"

    def action_invoice(self) :
        for rec in self :
            rec.state = "invoice"

    
