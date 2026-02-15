from odoo import models, fields, api
import random

class RaceParticipant(models.Model):
    _name = "karting.race.participant"
    _description = "Race Participant"

    race_id = fields.Many2one('karting.race', required=True, ondelete='cascade')
    participant_id = fields.Many2one('karting.participant', required=True)
    time = fields.Float(string="Time (seconds)")
    kart_number = fields.Integer(readonly=True)

    @api.model
    def create(self, vals):
        existing = self.search([
            ('race_id', '=', vals.get('race_id')),
            ('participant_id', '=', vals.get('participant_id'))
        ], limit=1)
        if existing:
            vals['kart_number'] = existing.kart_number
        elif not vals.get('kart_number'):
            vals['kart_number'] = random.randint(1, 99)
        return super().create(vals)