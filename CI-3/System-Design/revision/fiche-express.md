# System Design · Fiche express

## Répartir la charge

- Un proxy inverse reçoit les requêtes et choisit un serveur.
- **Algorithmes de répartition**
  - Round robin → alternance, 12 appels successifs sur 3 serveurs sains → 4 chacun.
  - Moins de connexions → privilégier le serveur le moins occupé selon le nombre de connexions actives.
- Panne → sonde active périodique ou détection passive lors d’une erreur réelle.

### Calculs du test de charge

- 500 appels en 2 s dont 490 succès → débit total 250/s, utile 245/s, erreurs 2 %.
- Durées individuelles cumulées de 30 s → latence moyenne 30 / 500 = 60 ms.
- 20 appels simultanés de 50 ms → plafond idéal 20 / 0,05 = 400 appels/s.
- Ajouter des serveurs aide peu quand le client impose déjà ce plafond.

## GraphQL · lire un schéma

- Query → lecture, mutation → modification, subscription → événements successifs.
- Un résolveur calcule un champ à partir du parent, des arguments et du contexte.
- Sélectionner les sous-champs des objets et arrêter la sélection aux scalaires.
- **Nullabilité des listes GraphQL**
  - `[Video!]!` → liste obligatoire, éléments obligatoires, liste vide valide.
  - `[Video!]` → liste éventuellement nulle, aucun élément nul.
- Erreur sur un champ obligatoire → propagation jusqu’au premier parent nullable.
- N+1 → une requête pour la liste puis une par élément, à regrouper avec DataLoader.

### Exemple de lecture

```graphql
query Detail($id: ID!) {
  video(id: $id) {
    title
    creator {
      name
    }
  }
}
```

- Hypothèse — le schéma expose `video(id: ID!): Video` avec les champs indiqués.
- Variables — `{"id":"7"}`.
- Spring — `@QueryMapping` pour la racine, `@Argument` pour l’entrée, `@SchemaMapping` pour un champ enfant.

## Cache · limiter les lectures en base

- Hit → valeur trouvée, miss → chargement nécessaire.
- Taux de succès $h = H/(H+M)$, avec $H$ succès et $M$ échecs.
- Une lecture par miss → charge en base $D(1-h)$ pour $D$ demandes par seconde.
- 500 000 demandes/s et capacité de 10 000/s → viser au moins 98 % de hits.

### Choisir une stratégie

- **Stratégies de lecture**
  - Cache-aside → l’application charge sur miss, écrit en base puis invalide.
  - Read-through → le cache charge lui-même.
- **Stratégies d’écriture**
  - Write-through → attendre cache et base.
  - Write-back → écriture différée, risque de perte.
  - Write-around → écriture directe en base, invalider la copie périmée.
- Durée de vie (TTL, Time To Live) courte → moins de données anciennes mais davantage de misses.

### Éviction après insertion de A, B, C puis lecture de A

- Capacité trois, nouvelle entrée D.
- **Politiques d’éviction**
  - FIFO (First In, First Out) → A, arrivée la plus ancienne.
  - LRU (Least Recently Used) → B, accès le plus ancien.
  - MRU (Most Recently Used) → A, dernier accès.
  - LFU (Least Frequently Used) → B ou C, selon le départage des fréquences.

## gRPC · appels de procédure à distance

- Contrat `.proto` → compilation → messages Protocol Buffers et code client/serveur.
- Transport HTTP/2, sérialisation binaire, numéros de champs stables.
- Client → canal puis stub, serveur → implémentation de la méthode générée.
- **Fin d’un appel gRPC**
  - Réponse réussie → `onNext` pour chaque message puis `onCompleted`.
  - Échec → `onError` termine le flux.

### Reconnaître le sens du flux

| Entrée   | Sortie   | Exemple                       |
| -------- | -------- | ----------------------------- |
| A        | B        | Conversion unique             |
| A        | stream B | Cotations successives         |
| stream A | B        | Bilan de plusieurs opérations |
| stream A | stream B | Messagerie bidirectionnelle   |

- `repeated` regroupe plusieurs valeurs dans un seul message.
- `stream` autorise plusieurs messages.

## Bloom · probabilité et déduplication

- Insérer une clé → mettre à 1 les $k$ cases déterminées par ses hachages.
- Tester les mêmes cases → un zéro prouve l’absence, tous les bits à 1 indiquent une présence possible.
- Effacer un bit partagé peut créer un faux négatif.
- Counting Bloom → compteurs pour retirer une clé effectivement insérée.

### Dimensionner le filtre

- $n$ clés distinctes, $m$ bits, $k$ hachages, $p$ probabilité cible de faux positif.
- $m = \lceil -n\ln(p)/(\ln 2)^2 \rceil$.
- $k \approx (m/n)\ln 2$, arrondi à un entier positif.
- $p_{FP} \approx (1-e^{-kn/m})^k$.
- 1 000 clés à 1 % → 9 586 bits, 1 199 octets compacts, 7 hachages.

### Décider sans perdre de données

1. Normaliser l’identifiant avant tout test.
2. Absence certaine → économiser la lecture de contrôle.
3. Présence possible → consulter le stockage exact et rejeter seulement le doublon confirmé.
4. Accepter uniquement après insertion atomique réussie, puis alimenter le filtre.
5. Après redémarrage, reconstruire le filtre depuis le stockage exact.

- 157 faux positifs parmi 90 000 nouvelles clés → environ 0,174 %.
- 89 843 lectures évitées à 50 µs → 4,49 s brutes avant coût du filtre.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
