from odoo import fields, models


class StageCandidature(models.Model):
    _name = "stage.candidature"
    _description = "Candidature de stage"

    offre_id = fields.Many2one("stage.offre", string="Offre", required=True, ondelete="cascade")
    etudiant_id = fields.Many2one("res.partner", string="Étudiant", required=True)
    date_candidature = fields.Date(string="Date de candidature", default=fields.Date.today)
    etat = fields.Selection(
        [
            ("en_attente", "En attente"),
            ("acceptee", "Acceptée"),
            ("refusee", "Refusée"),
        ],
        string="État",
        default="en_attente",
    )
    entreprise_id = fields.Many2one(related="offre_id.entreprise_id", string="Entreprise")

    _unique_offre_etudiant = models.Constraint(
        "UNIQUE(offre_id, etudiant_id)",
        "Un étudiant ne peut candidater qu'une seule fois à la même offre.",
    )
