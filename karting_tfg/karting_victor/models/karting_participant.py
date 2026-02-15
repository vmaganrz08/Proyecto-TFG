from odoo import models, fields

class Participant(models.Model):
    _name = "karting.participant"
    _description = "Participant"

    name = fields.Char(required=True)
    age = fields.Integer()
    email = fields.Char()
    phone = fields.Char()
    nationality = fields.Char()
    notes = fields.Text()
    circuit_times_ids = fields.One2many('karting.participant.circuit', 'participant_id', readonly=True)