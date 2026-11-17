from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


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

    @api.constrains("offre_id", "date_candidature")
    def _check_date_candidature(self):
        for candidature in self:
            date_limite = candidature.offre_id.date_limite_candidature
            if not date_limite:
                raise ValidationError(self.env._("Renseignez la date limite de candidature de l'offre."))
            if not candidature.date_candidature:
                raise ValidationError(self.env._("Renseignez la date de candidature."))
            if candidature.date_candidature > date_limite:
                raise ValidationError(self.env._("La date limite de candidature est dépassée."))

    def action_accepter(self):
        self.ensure_one()
        if self.etat != "en_attente":
            raise UserError(self.env._("Seule une candidature en attente peut être acceptée."))
        offre = self.offre_id
        if offre.etat != "publiee":
            raise UserError(self.env._("L'offre doit être publiée pour accepter une candidature."))
        places_restantes = offre.places_restantes
        if not places_restantes:
            raise UserError(self.env._("Il ne reste aucune place pour cette offre."))

        derniere_place = places_restantes == 1
        # Écrire sur l'offre à chaque acceptation pour sérialiser les acceptations concurrentes.
        offre.write({"etat": "pourvue" if derniere_place else "publiee"})
        self.write({"etat": "acceptee"})
        if derniere_place:
            offre._refuser_candidatures_en_attente()
        return True

    def action_refuser(self):
        self.ensure_one()
        if self.etat != "en_attente":
            raise UserError(self.env._("Seule une candidature en attente peut être refusée."))
        return self.write({"etat": "refusee"})
