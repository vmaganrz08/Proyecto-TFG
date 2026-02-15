from odoo import models, fields, api

class Circuit(models.Model):
    _name = "karting.circuit"
    _description = "Karting Circuit"

    name = fields.Char()
    country = fields.Char()
    city = fields.Char()
    length = fields.Float()
    turns = fields.Integer()
    participant_times_ids = fields.One2many('karting.participant.circuit', 'circuit_id', readonly=True)
    participant_count = fields.Integer(compute="_compute_participant_count")

    @api.depends('participant_times_ids')
    def _compute_participant_count(self):
        for rec in self:
            rec.participant_count = len(rec.participant_times_ids)