# Entraînement BPMN sur papier

## Exercice 1

### Énoncé

- Un demandeur externe envoie une demande de réservation.
- L’Accueil vérifie si la demande est complète.
- Si la demande est incomplète, l’Accueil notifie le refus.
- Si la demande est complète, l’équipe Technique relève les créneaux disponibles.
- En parallèle, l’Administration prépare les conditions de réservation.
- L’Accueil envoie la proposition au demandeur après la fin des deux tâches.
- Le demandeur dispose de 48 heures après l’envoi pour transmettre son accord.
- Si l’accord arrive avant l’échéance, l’Accueil confirme la réservation au demandeur.
- À l’échéance, l’Accueil clôt la demande si aucun accord n’est arrivé.

### Travail demandé

Dessinez le BPMN du service de réservation.

- Attribuez les tâches à l’Accueil, à l’équipe Technique et à l’Administration.
- Représentez le demandeur par un pool fermé.
- Nommez les conditions, les messages et les issues.

<details>
<summary>Voir correction</summary>

- Un XOR sépare les demandes complètes des demandes incomplètes.
- Deux AND ouvrent puis synchronisent les travaux parallèles.
- Une passerelle événementielle distingue l’arrivée de l’accord de l’expiration du délai.

[Corrigé complet de l’exercice 1](practice-solution.md#exercice-1)

</details>
