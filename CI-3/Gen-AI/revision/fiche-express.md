# IA générative — Fiche express

**Écrit de 30 minutes** · La moitié des questions portent sur les travaux pratiques (TP).

- Réponse expérimentale = observation → mécanisme → limite ou contrôle.
- Comparer deux modèles à données, graine, budget et métrique identiques.

## TP 01 — Reconstruire ou générer

- **Modèles de reconstruction**
  - **Autoencodeur** — encoder une entrée en un code compact, puis la reconstruire.
    - Un bon décodeur sur les codes appris peut échouer entre deux amas.
    - Débruitage = entrée corrompue, cible propre.
  - **Autoencodeur variationnel (VAE)** — l’encodeur prédit une moyenne et une log-variance par dimension.
    - Tirage différentiable $z=μ+\exp(\ell/2)\epsilon$ avec $\ell=\log σ^2$ et un bruit normal standard.
    - Perte = reconstruction + $β$ × divergence de Kullback-Leibler vers la normale standard.
    - $β$ élevé → espace plus régulier, risque de perdre de l’information.
    - Pour générer, décoder un tirage normal standard.
- **Tailles par axe** — entrée $n$, noyau $k$, pas $s$, remplissage $p$, dilatation 1.
  - Convolution = $\lfloor(n+2p-k)/s\rfloor+1$.
  - Transposée = $(n-1)s-2p+k+o$ avec ajustement de sortie $o$.
  - Pour $k=3,s=2,p=1$, 28 → 14 → 27 sans ajustement, 28 avec $o=1$.

## TP 02 — Réseau antagoniste génératif (GAN)

1. Entraîner le discriminateur sur réel → 1 et faux détaché → 0.
2. Recalculer le score du faux sans détacher pour entraîner le générateur vers 1.
3. Avec `BCEWithLogitsLoss`, passer les scores bruts.

- **Effondrement de modes** — le générateur répète quelques sorties convaincantes.
- **Conditionnement** — fournir la classe au générateur et au discriminateur.
- **Wasserstein** — critique sans sigmoïde, score réel moyen supérieur au score généré.
  - Pénalité de gradient → norme proche de 1 sur les interpolations.
- **Évaluation** — une image nette peut être une copie.
  - Score d’Inception élevé → confiance et diversité entre classes.
  - Distance de Fréchet faible → statistiques de caractéristiques plus proches des images réelles.

## TP 03 — Sens du temps et budget

- **Modèles génératifs continus**
  - **Diffusion** — image propre à 0 → bruit à T.
    - Apprendre le bruit ajouté, puis partir du bruit pour débruiter.
    - Dernier pas inverse sans bruit supplémentaire.
  - **Flow matching** — bruit à 0 → image à 1.
    - Sur la droite entre les deux, vitesse cible = image − bruit.
    - Euler avance de $Δt$ × vitesse prédite.
- **Guidage** — $f=f_{vide}+w(f_{classe}-f_{vide})$.
  - Pour $w=1$, une évaluation conditionnelle suffit.
  - Pour $w=4$, deux évaluations par pas → 30 pas coûtent 60 évaluations.
- **Augmentation** — comparer au réel dupliqué sur test réel indépendant.
  - Contrôler précision, variabilité, fidélité à la classe et quasi-copies.

## TP 04 — Attention

- Requêtes $Q$, clés $K$, valeurs $V$ → $\mathrm{softmax}(QK^T/\sqrt{d_k})V$.
- Masquer le futur avant softmax dans un modèle autorégressif.
- Entraînement décalé → `ABC` prédit `BCD`.
- Longueur doublée → quatre fois plus de scores par tête.
- Température basse → distribution plus concentrée.
- Image bruitée entièrement visible → attention sans masque causal.

## TP 05 — Choisir une adaptation

- **Méthodes selon le besoin**
  - **Format** → consigne + exemples, puis vérifier syntaxe et exactitude séparément.
  - **Information changeante** → génération augmentée par recherche (RAG).
    - Découper, indexer, retrouver les extraits, citer ou refuser.
    - Rappel à 3 avec une source attendue par question = succès dans les trois premiers / questions.
  - **Comportement stable** → adaptation de faible rang (LoRA).
    - Geler $W$ de taille $m×n$, ajouter $(α/r)BA$ avec $r(m+n)$ paramètres.
    - `B` initialisé à zéro préserve le modèle initial si `A` est aléatoire.
    - `-100` exclut les tokens du prompt de la perte, ils restent visibles comme contexte.
  - **Donnée en temps réel** → appeler un outil externe.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
