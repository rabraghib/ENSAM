from odoo import fields, models


class StageDomaine(models.Model):
    _name = "stage.domaine"
    _description = "Domaine"

    name = fields.Char(string="Nom", required=True)
    offre_ids = fields.One2many("stage.offre", "domaine_id", string="Offres")
