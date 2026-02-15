from odoo import models, fields, api
from odoo.exceptions import ValidationError

class KartingSale(models.Model):
    _name = 'karting.sale'
    _description = 'Venta de Tanda'

    name = fields.Char(readonly=True)
    customer_id = fields.Many2one('karting.participant', required=True)
    race_id = fields.Many2one('karting.race', required=True)
    date = fields.Date()
    amount = fields.Float(required=True)
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('paid', 'Pagado'),
        ('cancel', 'Cancelado')
    ], default='draft')
    mode = fields.Selection(
        related='race_id.mode',
        string="Modo de Tanda",
        store=True,
        readonly=True,
    )
    circuit_id = fields.Many2one(
        related='race_id.circuit_id',
        string="Circuito",
        store=True,
        readonly=True,
    )
    payment_date = fields.Date(string="Fecha de Pago", readonly=True)
    payment_method = fields.Selection([
        ('cash', 'Efectivo'),
        ('card', 'Tarjeta'),
    ])

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].search([('code', '=', 'karting.sale')], limit=1)
        last_res = self.search([('name', 'like', 'RESERVE_%')], order='id desc', limit=1)
        if seq and last_res and last_res.name:
            last_num = int(last_res.name.replace('RESERVE_', ''))
            if seq.number_next <= last_num:
                seq.number_next = last_num + 1
        if not vals.get('name') or vals.get('name') == '/':
            vals['name'] = self.env['ir.sequence'].next_by_code('karting.sale') or '/'
        if vals.get('race_id') and not vals.get('date'):
            race = self.env['karting.race'].browse(vals['race_id'])
            vals['date'] = race.date
        return super().create(vals)

    def action_mark_paid(self):
        for rec in self:
            rec.state = 'paid'
            rec.payment_date = fields.Date.today()

    def action_mark_cancel(self):
        for rec in self:
            rec.state = 'cancel'

    def action_mark_draft(self):
        for rec in self:
            rec.state = 'draft'

    def print_report(self):
        for rec in self:
            if rec.state != 'paid':
                raise ValidationError("Solo puedes imprimir el ticket si la venta está pagada.")
        return self.env.ref('karting_javi_victor.action_report_karting_sale').report_action(self)

    @api.model
    def cancel_sales_for_race(self, race_id):
        sales = self.search([('race_id', '=', race_id)])
        for sale in sales:
            sale.state = 'cancel'
    @api.constrains('state', 'payment_method')

    def _check_payment_method(self):
        for rec in self:
            if rec.state == 'paid' and not rec.payment_method:
                raise ValidationError("Debes indicar el método de pago cuando la venta está marcada como Pagada.")