# Corrigé BPMN

## Exercice 1

### 1. Placer les participants

- **Service de réservation** · Pool ouvert.
- **Accueil, Technique et Administration** · Trois lanes dans ce pool.
- **Demandeur** · Pool fermé avec des messages à sa frontière.

### 2. Tracer la décision et le travail parallèle

```text
○ Demande reçue [Accueil, enveloppe]
↓
Vérifier la demande [Accueil]
↓
◇X Demande complète ?
├─ [Non] → Notifier le refus [Accueil] → Fin « Demande refusée »
└─ [Oui] → ◇+
           ├→ Relever les créneaux [Technique] ──────────┐
           └→ Préparer les conditions [Administration] ──┴→ ◇+
                                                            ↓
                                                  Envoyer la proposition [Accueil]
```

- Inscrivez les conditions sur les deux flèches du XOR.
- Faites passer les flux de séquence entre les lanes au sein du pool.
- Placez le second AND avant l’envoi de la proposition.

### 3. Tracer l’attente de l’accord

```text
Envoyer la proposition [Accueil]
↓
Passerelle événementielle [Accueil]
├→ ◎ Accord reçu [enveloppe] → Confirmer la réservation → Fin « Réservation confirmée »
└→ ◎ Délai de 48 h écoulé [horloge] → Clore la demande → Fin « Demande expirée »
```

- Dessinez les deux événements d’attente avec un double cercle.
- Placez les tâches après l’attente dans la lane Accueil.
- Dessinez les trois issues du processus avec des cercles épais.

### 4. Ajouter les flux de message

| Message      | Source                             | Destination               |
| ------------ | ---------------------------------- | ------------------------- |
| Demande      | Pool Demandeur                     | Début « Demande reçue »   |
| Refus        | Tâche « Notifier le refus »        | Pool Demandeur            |
| Proposition  | Tâche « Envoyer la proposition »   | Pool Demandeur            |
| Accord       | Pool Demandeur                     | Événement « Accord reçu » |
| Confirmation | Tâche « Confirmer la réservation » | Pool Demandeur            |

- Tracez ces messages avec des flèches en tirets.

### 5. Vérifier les chemins

- **Demande incomplète** · Le processus s’arrête après la notification du refus.
- **Une équipe termine plus tard** · Le second AND retient l’envoi de la proposition.
- **Accord avant l’échéance** · La branche de confirmation se déclenche.
- **Échéance sans accord** · La branche de clôture se déclenche.

[Retour à l’énoncé](practice-statement.md#exercice-1)
