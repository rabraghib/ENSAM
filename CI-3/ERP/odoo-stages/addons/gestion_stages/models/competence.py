from odoo import fields, models


class StageCompetence(models.Model):
    _name = "stage.competence"
    _description = "Compétence"

    name = fields.Char(string="Nom", required=True)
