from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

class StageOffre(models.Model):
    _name = "stage.offre"
    _description = "Offre de stage"
    _order = "date_debut desc"

    name = fields.Char(string="Intitulé", required=True)
    description = fields.Text(string="Description")
    lieu = fields.Char(string="Lieu")
    duree = fields.Integer(string="Durée (mois)", default=2)
    gratification = fields.Float(string="Gratification mensuelle")
    date_debut = fields.Date(string="Date de début")
    date_fin = fields.Date(string="Date de fin", compute="_compute_date_fin", store=True)
    date_limite_candidature = fields.Date(string="Date limite de candidature")
    teletravail = fields.Boolean(string="Télétravail possible")
    etat = fields.Selection(
        [
            ("brouillon", "Brouillon"),
            ("publiee", "Publiée"),
            ("pourvue", "Pourvue"),
            ("annulee", "Annulée"),
        ],
        string="État",
        default="brouillon",
    )

    domaine_id = fields.Many2one(
        "stage.domaine", string="Domaine", required=True, ondelete="restrict"
    )
    competence_ids = fields.Many2many("stage.competence", string="Compétences")
    entreprise_id = fields.Many2one("res.partner", string="Entreprise")
    responsable_id = fields.Many2one(
        "res.users",
        string="Responsable pédagogique",
        default=lambda self: self.env.user,
    )
    candidature_ids = fields.One2many("stage.candidature", "offre_id", string="Candidatures")
    nb_candidatures = fields.Integer(
        string="Nombre de candidatures", compute="_compute_nb_candidatures"
    )
    nb_places = fields.Integer(string="Nombre de places", default=1, required=True)
    places_restantes = fields.Integer(string="Places restantes", compute="_compute_places_restantes")

    @api.depends("date_debut", "duree")
    def _compute_date_fin(self):
        for offre in self:
            if offre.date_debut:
                offre.date_fin = offre.date_debut + relativedelta(months=offre.duree)
            else:
                offre.date_fin = False

    @api.depends("candidature_ids")
    def _compute_nb_candidatures(self):
        for offre in self:
            offre.nb_candidatures = len(offre.candidature_ids)

    @api.depends("nb_places", "candidature_ids.etat")
    def _compute_places_restantes(self):
        for offre in self:
            offre.places_restantes = max(0, offre.nb_places - offre._nombre_candidatures_acceptees())

    def _nombre_candidatures_acceptees(self):
        return len(self.candidature_ids.filtered(lambda candidature: candidature.etat == "acceptee"))

    @api.onchange("entreprise_id")
    def _onchange_entreprise_id(self):
        if not self.lieu and self.entreprise_id.city:
            self.lieu = self.entreprise_id.city

    @api.constrains("duree")
    def _check_duree(self):
        for offre in self:
            if not 1 <= offre.duree <= 6:
                raise ValidationError(self.env._("La durée doit être comprise entre 1 et 6 mois."))

    @api.constrains("gratification")
    def _check_gratification(self):
        for offre in self:
            if offre.gratification < 0:
                raise ValidationError(self.env._("La gratification mensuelle ne peut pas être négative."))

    @api.model_create_multi
    def create(self, vals_list):
        offres = super().create(vals_list)
        offres._check_date_limite_candidature()
        return offres

    @api.constrains("date_debut", "date_limite_candidature")
    def _check_date_limite_candidature(self):
        for offre in self:
            if not offre.date_limite_candidature:
                raise ValidationError(self.env._("Renseignez la date limite de candidature."))
            if offre.date_debut and offre.date_limite_candidature >= offre.date_debut:
                raise ValidationError(self.env._(
                    "La date limite de candidature doit précéder la date de début."
                ))

    @api.constrains("nb_places")
    def _check_nb_places(self):
        for offre in self:
            if offre.nb_places < 1:
                raise ValidationError(self.env._("Le nombre de places doit être d'au moins 1."))
            nb_acceptees = offre._nombre_candidatures_acceptees()
            if offre.nb_places < nb_acceptees:
                raise ValidationError(self.env._(
                    "Le nombre de places ne peut pas être inférieur au nombre de candidatures acceptées."
                ))
            if offre.etat == "pourvue" and offre.nb_places != nb_acceptees:
                raise ValidationError(self.env._("Le nombre de places d'une offre pourvue est fixe."))
            if offre.etat == "publiee" and offre.nb_places == nb_acceptees:
                offre.write({"etat": "pourvue"})
                offre._refuser_candidatures_en_attente()

    def _refuser_candidatures_en_attente(self):
        en_attente = self.candidature_ids.filtered(lambda candidature: candidature.etat == "en_attente")
        en_attente.write({"etat": "refusee"})

    def action_publier(self):
        self.ensure_one()
        if self.etat != "brouillon":
            raise UserError(self.env._("Seule une offre en brouillon peut être publiée."))
        if not self.entreprise_id or not self.date_debut:
            raise UserError(self.env._("Renseignez l'entreprise et la date de début avant de publier."))
        self._check_date_limite_candidature()
        if not self.places_restantes:
            raise UserError(self.env._("Il doit rester au moins une place pour publier l'offre."))
        return self.write({"etat": "publiee"})

    def action_annuler(self):
        self.ensure_one()
        if self.etat not in ("brouillon", "publiee"):
            raise UserError(self.env._("Seule une offre en brouillon ou publiée peut être annulée."))
        return self.write({"etat": "annulee"})

    def action_remettre_brouillon(self):
        self.ensure_one()
        if self.etat != "annulee":
            raise UserError(self.env._("Seule une offre annulée peut être remise en brouillon."))
        return self.write({"etat": "brouillon"})
