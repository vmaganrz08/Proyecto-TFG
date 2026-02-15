from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Race(models.Model):
    _name = "karting.race"
    _description = "Race"

    name = fields.Char()
    circuit_id = fields.Many2one('karting.circuit', required=True)
    date = fields.Date()
    mode = fields.Selection([
        ('training', 'Training'),
        ('competition', 'Competition')
    ], required=True)
    notes = fields.Text()
    participant_line_ids = fields.One2many('karting.race.participant', 'race_id', string="Participants")

    participant_count = fields.Integer(
    string="Nº Participantes",
    compute="_compute_participant_count",
    store=True
)

    @api.depends('participant_line_ids.participant_id')
    def _compute_participant_count(self):
        for rec in self:
            unique_ids = set(line.participant_id.id for line in rec.participant_line_ids if line.participant_id)
            rec.participant_count = len(unique_ids)

    @api.model
    def create(self, vals):
        # Automacizacion del nombre de la carrera
        circuit = self.env['karting.circuit'].browse(vals['circuit_id'])
        count = self.search_count([('circuit_id', '=', circuit.id)])
        name = f"RACE_{circuit.name.upper()}_{count + 1}"
        vals['name'] = name
        race = super().create(vals)

        # Actualiza el mejor tiempo de cada participante en el circuito
        for line in race.participant_line_ids:
            pc_obj = self.env['karting.participant.circuit']
            pc = pc_obj.search([
                ('participant_id', '=', line.participant_id.id),
                ('circuit_id', '=', race.circuit_id.id)
            ], limit=1)
            if pc:
                if not pc.best_time or (line.time and line.time < pc.best_time):
                    pc.best_time = line.time
            else:
                pc_obj.create({
                    'participant_id': line.participant_id.id,
                    'circuit_id': race.circuit_id.id,
                    'best_time': line.time,
                })
                
        # Crear una venta por cada participante único
        Sale = self.env['karting.sale']
        participant_ids = set()
        for line in race.participant_line_ids:
            if line.participant_id.id not in participant_ids:
                participant_ids.add(line.participant_id.id)
                # Determinar el precio según el modo de la carrera
                if race.mode == 'training':
                    amount = 20.0
                elif race.mode == 'competition':
                    amount = 50.0
                else:
                    amount = 0.0
                Sale.create({
                    'customer_id': line.participant_id.id,
                    'race_id': race.id,
                    'date': race.date,
                    'amount': amount,
                })
        return race

    def action_print_report(self):
        if self.mode == 'competition':
            return self.env.ref('karting_javi_victor.report_competition').report_action(self)
        else:
            return self.env.ref('karting_javi_victor.report_training').report_action(self)

    def action_view_sales(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Ventas de la Tanda',
            'res_model': 'karting.sale',
            'view_mode': 'tree,form',
            'domain': [('race_id', '=', self.id)],
            'context': dict(self.env.context),
        }

