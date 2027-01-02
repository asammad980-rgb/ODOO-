from odoo import models, fields
from odoo.exceptions import UserError

class Appointment(models.Model) :
    _name = 'appointment.details'
    _description = 'booking master'

    patient_id=fields.Many2one('patient.details', string='Patient', required=True)
    doctor=fields.Many2one('doctor.details', string='Doctor', required=True)
    department=fields.Many2one('department.details', string='department', required=True)
    appointment_date=fields.Date(string='Appointment Date', required=True)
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

    invoice_id = fields.Many2one('account.move', string='Invoice')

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
        self.ensure_one()

        product = self.env['product.product'].search([('name','=','Consultation')], limit=1)
        if not product:
            raise UserError("Consultation product not found. Please create a product named 'Consultation'.")

        invoice_vals = {
            'move_type': 'out_invoice',
            'partner_id': self.patient_id.partner_id.id,
            'invoice_date': fields.Date.context_today(self),
            'invoice_line_ids': [(0,0,{
                'product_id': product.id,
                'name': 'Consultation',
                'quantity':1,
                'price_unit': product.lst_price,
            })],
        }

        invoice = self.env['account.move'].create(invoice_vals)
        self.invoice_id = invoice.id

        return {
                    'type': 'ir.actions.act_window',
                    'name': 'Invoice',
                    'res_model': 'account.move',
                    'view_mode': 'form',
                    'res_id': invoice.id,
                    'target': 'current',
                }

    def action_view_invoice(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Customer Invoice',
            'view_mode': 'tree,form',
            'count' : self.invoice_id.id,
            'res_model': 'account.move',
            'res_id': self.invoice_id.id,
            'target': 'current'
        }
        