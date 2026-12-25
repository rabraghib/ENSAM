# IA générative — Fiche express

**Écrit de 30 minutes** · La moitié des questions portent sur les travaux pratiques (TP).

- Réponse expérimentale = observation → mécanisme → limite ou contrôle.
- Comparer deux modèles à données, graine, budget et métrique identiques.

## Choisir le modèle · Une ligne par mécanisme

| Modèle                               | Entrée pendant la génération | Ce que le réseau apprend            |
| ------------------------------------ | ---------------------------- | ----------------------------------- |
| Autoencoder (AE)                     | Code issu d’une image        | Reconstruire cette image            |
| Variational Autoencoder (VAE)        | Code tiré du prior           | Décoder un espace latent régularisé |
| Generative Adversarial Network (GAN) | Bruit et classe éventuelle   | Tromper un discriminateur           |
| Diffusion                            | Bruit initial                | Retirer progressivement le bruit    |
| Flow Matching                        | Point de départ bruité       | Prédire une vitesse de transport    |
| Transformer autorégressif            | Préfixe de tokens            | Prédire le token suivant            |

## TP 01 · Convolution, latent space et loss

| Question                           | Réponse courte                                                         |
| ---------------------------------- | ---------------------------------------------------------------------- |
| Pourquoi 27 et 28 donnent-ils 14 ? | Le stride 2 suivi de l’arrondi efface la distinction                   |
| Que fait output_padding = 1 ?      | Sélectionne la taille 28 sans récupérer les valeurs perdues            |
| Transpose ou inverse ?             | L’adjointe vérifie le produit scalaire ⟨Ax,y⟩ = ⟨x,Aᵀy⟩                |
| Pourquoi un damier ?               | Recouvrement inégal des contributions transposées                      |
| Pourquoi un AE interpole mal ?     | Les régions entre codes appris peuvent rester vides                    |
| Pourquoi un VAE peut être flou ?   | La reconstruction peut moyenner des solutions plausibles               |
| Pourquoi reparameterize ?          | Isoler le bruit pour dériver par rapport à la moyenne et à la variance |

- **Convolution · dilation 1**
  - n = entrée, k = noyau, s = stride, p = padding, o = output_padding.
  - Sortie = floor((n + 2p − k)/s) + 1.
  - Transposée = (n − 1)s − 2p + k + o.
  - n = 28, k = 3, s = 2, p = 1 → 14 → 27 + o.
- **Denoising AE** — Entrée bruitée, cible propre.
- **VAE** — z = μ + exp(ℓ/2) × ε avec ε normal standard.
  - Loss = reconstruction + β × KL.
  - β élevé → régularisation accrue, reconstruction parfois moins fidèle.
  - Génération → décoder un échantillon normal standard.
- **Convolution** — Nombre de paramètres avec biais = (hauteur × largeur × canaux entrants + 1) × canaux sortants.
  - 16 filtres de 3 × 3 sur un seul canal → 160 paramètres indépendants de la taille de l’image.
- **Loss du VAE**
  - Binary Cross-Entropy (BCE) → reconstruction de pixels normalisés sous hypothèse de Bernoulli.
  - Mean Squared Error (MSE) → erreur quadratique sous hypothèse gaussienne à variance fixe.
  - Kullback–Leibler (KL) par dimension → ½ × (μ² + exp(ℓ) − 1 − ℓ), avec ℓ = log variance.
  - μ = 0 et ℓ = 0 → KL nulle pour cette dimension.
  - Posterior collapse → le décodeur ignore le code, à vérifier en perturbant z.
- **Test contrôlé** — Comparer reconstruction, interpolation et génération depuis le prior séparément.

## TP 02 · GAN training

| Variante                   | Modification                      | Test à retenir                                |
| -------------------------- | --------------------------------- | --------------------------------------------- |
| Deep Convolutional GAN     | Convolutions et upsampling appris | Examiner la structure spatiale et les damiers |
| Conditional GAN            | Classe fournie à G et D           | Bruit fixe, étiquettes 2 → 0 → 2 → 6          |
| Auxiliary Classifier GAN   | D prédit source et classe         | Distinguer réalisme et conformité à la classe |
| Wasserstein GAN            | Critic à score libre              | Écart entre scores réels et générés           |
| WGAN avec gradient penalty | Pénalité sur les interpolations   | Norme du gradient proche de 1                 |

- **Gradient flow**
  - D apprend réel → 1 et faux → 0, puis G vise 1 pour les faux.
  - `BCEWithLogitsLoss` attend les logits bruts sans sigmoid préalable.
  - Étape D → `fake.detach()` bloque le gradient vers G.
  - Étape G → recalculer D(fake) après la mise à jour de D et conserver le chemin vers G.
  - Pour « 2026 », les deux 2 doivent coïncider à bruit et conditions identiques en mode déterministe.
- **Lecture des scores**
  - Mode collapse → peu de modes couverts, même si les exemples sont nets.
  - Laplacien élevé → contours forts ou bruit.
  - Inception Score élevé → prédictions confiantes et classes variées, sans référence réelle.
  - Fréchet Inception Distance faible → distributions de caractéristiques proches, sans garantie de nouveauté.
  - Sur huit amas → compter les amas couverts et vérifier leur équilibre.
- **Loss à minimiser**
  - Non-saturating GAN → G minimise −log D(G(z)).
  - WGAN-GP → critic minimise moyenne(fake) − moyenne(real) + pénalité.
  - G minimise l’opposé du score moyen des faux.

## TP 03 · Noise prediction vs velocity prediction

| Repère          | Diffusion               | Flow Matching sur segment |
| --------------- | ----------------------- | ------------------------- |
| Temps 0         | Image propre            | Bruit                     |
| Temps final     | Bruit approximatif      | Image                     |
| Cible du réseau | Bruit ajouté ε          | Image − bruit             |
| Génération      | Temps décroissant       | Temps croissant           |
| Réduire les pas | DDIM sur grille réduite | Euler avec plus grand pas |

- **Équations à appliquer**
  - Diffusion → xₜ = √ᾱₜ x₀ + √(1 − ᾱₜ) ε.
  - Flow → xₜ = (1 − t) bruit + t image.
  - Euler → x suivant = x actuel + Δt × vitesse prédite.
  - Guidance → f = fᵤ + w(f_c − fᵤ), u sans classe et c avec classe.
- **Denoising Diffusion Probabilistic Model (DDPM)**
  - Poser αₜ = 1 − βₜ et prendre le produit cumulé des α jusqu’au pas t.
  - Si le produit vaut 0,026 → amplitude du signal ≈ 0,161 et amplitude du bruit ≈ 0,987.
  - L’entraînement tire un pas aléatoire et minimise l’erreur entre bruit réel et bruit prédit.
  - Dernier pas inverse → aucun nouveau bruit aléatoire.
- **Denoising Diffusion Implicit Models (DDIM)** — À η = 0, le même bruit initial et les mêmes conditions donnent la même trajectoire déterministe.
- **Classifier-free guidance**
  - w = 0 → génération sans classe, mais le modèle a appris des chiffres.
  - w = 1 → prédiction conditionnelle seule.
  - w > 1 → guidage renforcé, diversité potentiellement réduite.
  - 50 pas guidés à deux prédictions → 100 évaluations du réseau.
- **Euler et Reflow**
  - Sur deux lunes, un grand pas suit une vitesse moyenne et peut manquer la courbure.
  - Reflow → générer des paires bruit–sortie avec le premier modèle puis réentraîner sur leurs segments.
  - Comparer les méthodes à nombre d’évaluations égal.
- **Data augmentation** — Comparer à la duplication des données réelles avec le même budget et un test réel indépendant.

## TP 04 · Transformer shapes

| Objet      | Forme par tête | Rôle                           |
| ---------- | -------------- | ------------------------------ |
| Query Q    | T × dₖ         | Ce que cherche chaque token    |
| Key K      | T × dₖ         | Ce que chaque token propose    |
| Value V    | T × dᵥ         | Information transmise          |
| Scores QKᵀ | T × T          | Compatibilités entre positions |
| Sortie     | T × dᵥ         | Somme pondérée des valeurs     |

- **Préparation**
  - Byte Pair Encoding (BPE) → fusionner progressivement des paires fréquentes.
  - Embedding → vecteur appris pour chaque identifiant de token.
  - Positional encoding → rendre l’ordre exploitable.
- **Calcul**
  - T = nombre de tokens, dₖ et dᵥ = dimensions des clés et des valeurs.
  - Attention = softmax(QKᵀ / √dₖ + masque) V.
  - Entraînement décalé → ABC prédit BCD.
  - Diviser par √dₖ limite la saturation du softmax.
  - Softmax par ligne → somme des poids égale à 1.
  - Multi-head attention → concaténer les têtes puis projeter.
  - Residual connection → ajouter l’entrée du sous-bloc.
  - Layer normalization → normaliser les caractéristiques de chaque token.
  - Feed-forward network → transformer chaque position indépendamment.
- **Causal mask · Avant softmax**

```text
       A    B    C
A      0   −∞   −∞
B      0    0   −∞
C      0    0    0
```

- **Fuite de cible** — Sans masque, la position A voit déjà le B qu’elle doit prédire.
- **Coût** — 128 → 256 tokens donne 16 384 → 65 536 scores par tête.
- **Génération** — Diviser les logits par la température, puis normaliser et échantillonner.
- **Diffusion Transformer** — Les patchs bruités sont disponibles ensemble, donc aucune position future à cacher.

## TP 05 · Prompting, retrieval et fine-tuning

| Symptôme                             | Action                        | Vérification                             |
| ------------------------------------ | ----------------------------- | ---------------------------------------- |
| Réponse mal formatée                 | Prompt avec exemples          | Valider la syntaxe et le fond séparément |
| Fait absent du contexte              | Inspecter le retrieval        | Source attendue dans le top k ?          |
| Bonne source, mauvaise réponse       | Contraindre la génération     | Exiger preuve, citation ou abstention    |
| Référence produit exacte             | Recherche lexicale            | Le code précis ressort-il ?              |
| Reformulation sémantique             | Embeddings et recherche dense | Tester plusieurs paraphrases             |
| Style stable sur de nombreux tickets | Supervised Fine-Tuning (SFT)  | Mesurer sur tickets jamais vus           |
| Stock actuel ou calcul               | Appeler un outil              | Vérifier le résultat retourné            |

- **Retrieval-Augmented Generation (RAG)**
  - Indexation → découpage, embeddings, stockage avec identifiants de source.
  - Question → recherche top k, ajout du contexte, génération ancrée dans les passages.
  - Une source attendue par question, 8 succès sur 10 dans le top 3 → Recall@3 = 80 %.
  - Reciprocal Rank Fusion → additionner 1/(constante + rang) sans mélanger les échelles de scores.
- **Low-Rank Adaptation (LoRA)**
  - W gelée, W adaptée = W + (α/r) BA avec r(m+n) paramètres entraînables.
  - A de forme r × n, B de forme m × r → BA de forme m × n.
  - m = n = 512 et r = 8 → 8 192 paramètres entraînables contre 262 144, soit 3,125 %.
  - A aléatoire et B nul → modèle initial inchangé, B peut apprendre au premier pas.
  - A et B nuls → les deux gradients du produit sont nuls.
  - Quantized LoRA → base gelée quantifiée pour réduire la mémoire.
  - SFT → `-100` masque la contribution du prompt à la loss, pas sa visibilité dans l’attention.

### Pièges des TP · Comparer à budget égal

| Test            | Ce qui reste fixe           | Ce qui change                       |
| --------------- | --------------------------- | ----------------------------------- |
| Interpolation   | Décodeur, deux codes        | z = (1 − t) z₁ + t z₂               |
| Denoising       | Cible propre                | Intensité du bruit ajouté           |
| Conditional GAN | Bruit                       | Classe demandée                     |
| Guidance        | Bruit initial et classe     | Poids w                             |
| Augmentation    | Test réel indépendant       | Données synthétiques ou duplication |
| Fine-tuning     | Tickets de test et métrique | Adaptateur activé ou désactivé      |

- **Séquences**
  - Recurrent Neural Network (RNN) → calcul séquentiel et risque de vanishing gradient.
  - Long Short-Term Memory (LSTM) → portes pour conserver ou oublier des informations.
  - Transformer → positions parallélisables pendant l’entraînement, génération autorégressive séquentielle.
  - Bigram → seulement le dernier token, sans contexte plus long.
- **Mémoire · Estimation hors activations**
  - N poids, fraction f de paramètres supplémentaires entraînés.
  - Full fine-tuning → 16N octets selon les hypothèses du TP.
  - LoRA → (2 + 16f)N octets.
  - QLoRA → (0,5 + 16f)N octets.
- **Préférences**
  - Reinforcement Learning from Human Feedback → apprentissage avec modèle de récompense.
  - Direct Preference Optimization → optimisation sur paires préférée et rejetée.

## Calculs flash · Vérifier sans notebook

| Données                                        | Calcul              | Conclusion                                  |
| ---------------------------------------------- | ------------------- | ------------------------------------------- |
| VAE · μ = 1, variance = 1                      | (1 + 1 − 1 − 0) / 2 | KL = 0,5 par dimension                      |
| GAN · 8 amas attendus, 2 occupés               | 2 / 8               | 25 % de couverture malgré des images nettes |
| Guidance · score libre 2, conditionné 5, w = 4 | 2 + 4 × (5 − 2)     | 14, extrapolation                           |
| Euler · x = 1, vitesse = −2, Δt = 0,25         | 1 − 0,5             | x suivant = 0,5                             |
| Attention · 8 têtes, 128 tokens                | 8 × 128²            | 131 072 scores par exemple et par couche    |
| LoRA · rang 8, matrice 512 × 512               | 8 × (512 + 512)     | 8 192 poids entraînables                    |

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
