# Architecture microservices · Fiche express

## Découper un domaine

- **Styles d’architecture**
  - Monolithe → une unité déployée, appels locaux, évolution coordonnée.
  - Microservices → contrats réseau, données privées, déploiements autonomes et pannes partielles.
- **Mise à l’échelle**
  - Échelle verticale → renforcer une machine.
  - Échelle horizontale → répliquer et répartir le trafic.
- Atelier métier → acteur, commande à l’infinitif, événement au passé, point à clarifier.
- Contexte délimité → langage et règles cohérents, parfois un simple module.
- Agrégat → objets dont les règles doivent rester vraies après chaque modification.
- Tables partagées et déploiements solidaires → risque de monolithe distribué.

### LivrEat

- Validation → autorisation du paiement → acceptation du restaurant → affectation → livraison → débit.
- **Traitement des refus**
  - Refus avant débit → libérer l’autorisation.
  - Refus après débit → rembourser.
- **Répartition des responsabilités**
  - Passerelle → routage et authentification.
  - Service → règles métier et autorisations.

## Requête web et commande

- GET lit, POST crée, PUT remplace, PATCH modifie partiellement, DELETE supprime.
- GET, PUT et DELETE sont idempotents par définition.
- POST rejoué → une même clé d’idempotence permet de retrouver le résultat enregistré.
- `Content-Type` décrit le corps envoyé, `Accept` le format de réponse souhaité.
- Spring → contrôleur, objet de transfert validé, service métier, dépôt.
- `@RestControllerAdvice` centralise les erreurs.

| Situation                                            | Réponse                               |
| ---------------------------------------------------- | ------------------------------------- |
| Saisie invalide dans le Catalogue                    | 400                                   |
| Plat absent du restaurant demandé                    | 404 dans Catalogue, 422 dans Commande |
| Plat indisponible                                    | 422 dans Commande                     |
| Catalogue obligatoire inaccessible                   | 503 après reprises                    |
| Livraison facultative inaccessible                   | 201 sans estimation                   |
| Format demandé impossible / corps non pris en charge | 406 / 415                             |

### Règles du scénario

- Le Catalogue fixe les prix → 2 × 75 + 95 = 245 DH.
- Catalogue → connexion 1 s, lecture 2 s.
- Deux reprises après le premier essai → 3 × 2 + 0,2 + 0,4 ≈ 6,6 s hors aléa.
- Livraison → connexion 500 ms, lecture 1 s.
- FastAPI valide avec Pydantic → erreur 422 pour une adresse trop courte ou une quantité inférieure à 1.
- **Calcul de la livraison**
  - Estimation = 10 + 2 × nombre d’articles + trajet en minutes.
  - Rabat 15, Salé 20, Casablanca 35, ailleurs 25.
  - Trajet ≤ 20 min → 10 DH, sinon 15 DH.

## Kafka

- Enregistrer la commande puis publier le fait sur `commandes.creees`.
- `orderId` sert de clé de partition et `messageId` sert à reconnaître un doublon.
- Ordre garanti dans une partition uniquement.
- **Groupes de consommateurs**
  - Deux groupes → deux lectures indépendantes.
  - Même groupe et une seule partition → un seul lecteur actif.
- Offset = position dans la partition.
- Panne après crédit mais avant validation de l’offset → risque de crédit en double.
- Enregistrer le crédit et l’identifiant unique dans une même transaction.
- Un arrêt de Notification laisse les commandes avancer tant que le courtier reste disponible.

## Qualité et diagnostic

- OpenAPI décrit le contrat, un test consommateur détecte une rupture comme un champ renommé.
- **Sondes de santé**
  - Liveness → faut-il redémarrer ?
  - Readiness → peut-on router du trafic ?
- **États du disjoncteur**
  - Disjoncteur fermé → attendre au moins 4 appels, ouvrir dès 2 échecs sur 4.
  - Ouvert → rejet local sans appel puis un essai après 10 s.
  - Semi-ouvert → succès ferme, échec rouvre.
- Grafana montre le symptôme, Prometheus collecte les mesures, Jaeger localise l’étape lente, les journaux expliquent la cause.
- À 900 ms, le délai de 1 s est respecté malgré une mauvaise latence.
- À 1 500 ms, les expirations déclenchent des replis puis des refus rapides une fois le circuit ouvert.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
