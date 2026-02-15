from odoo import models, fields

class ParticipantCircuit(models.Model):
    _name = "karting.participant.circuit"
    _description = "Participant-Circuit Relation"

    participant_id = fields.Many2one('karting.participant', required=True, ondelete='cascade')
    circuit_id = fields.Many2one('karting.circuit', required=True, ondelete='cascade')
    best_time = fields.Float()