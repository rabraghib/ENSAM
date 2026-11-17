from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    est_entreprise_accueil = fields.Boolean(string="Entreprise d'accueil")
    offre_ids = fields.One2many("stage.offre", "entreprise_id", string="Offres de stage")
    nb_offres = fields.Integer(string="Nombre d'offres", compute="_compute_nb_offres")

    @api.depends("offre_ids")
    def _compute_nb_offres(self):
        for contact in self:
            contact.nb_offres = len(contact.offre_ids)
