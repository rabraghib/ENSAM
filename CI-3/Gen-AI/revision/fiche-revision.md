# IA générative · Fiche de révision

**Épreuve écrite de 30 minutes** · 50 % des questions proviendront des travaux pratiques (TP) selon l’enseignant.

[Examen blanc sur 20](practice-statement.md) · [Corrigé détaillé](practice-solution.md) · [QCM complémentaire](quiz-v1.json)

- Pour une question expérimentale, donne le constat mesuré, explique le mécanisme, puis indique une limite ou un contrôle à réaliser.

## Choisir le modèle · Une ligne par mécanisme

| Modèle                               | Entrée pendant la génération | Ce que le réseau apprend            |
| ------------------------------------ | ---------------------------- | ----------------------------------- |
| Autoencoder (AE)                     | Code issu d’une image        | Reconstruire cette image            |
| Variational Autoencoder (VAE)        | Code tiré du prior           | Décoder un espace latent régularisé |
| Generative Adversarial Network (GAN) | Bruit et classe éventuelle   | Tromper un discriminateur           |
| Diffusion                            | Bruit initial                | Retirer progressivement le bruit    |
| Flow Matching                        | Point de départ bruité       | Prédire une vitesse de transport    |
| Transformer autorégressif            | Préfixe de tokens            | Prédire le token suivant            |

## 1 · Autoencodeurs et espace latent — C01 et TP 01

### Convolution, latent space et loss

| Question                           | Réponse courte                                                         |
| ---------------------------------- | ---------------------------------------------------------------------- |
| Pourquoi 27 et 28 donnent-ils 14 ? | Le stride 2 suivi de l’arrondi efface la distinction                   |
| Que fait output_padding = 1 ?      | Sélectionne la taille 28 sans récupérer les valeurs perdues            |
| Transpose ou inverse ?             | L’adjointe vérifie le produit scalaire ⟨Ax,y⟩ = ⟨x,Aᵀy⟩                |
| Pourquoi un damier ?               | Recouvrement inégal des contributions transposées                      |
| Pourquoi un AE interpole mal ?     | Les régions entre codes appris peuvent rester vides                    |
| Pourquoi un VAE peut être flou ?   | La reconstruction peut moyenner des solutions plausibles               |
| Pourquoi reparameterize ?          | Isoler le bruit pour dériver par rapport à la moyenne et à la variance |

### Calculer les formes avant de coder

- Pour un axe de longueur $n$, noyau $k$, pas $s$, padding symétrique $p$, dilation 1 et groupes 1, avec $o$ pour `output_padding` :

| Couche                 | Taille de sortie       | Forme des poids PyTorch |
| ---------------------- | ---------------------- | ----------------------- |
| Convolution            | $⌊(n+2p-k)/s⌋+1$       | `(Cout,Cin,k,k)`        |
| Convolution transposée | $(n-1)s-2p+k+o$        | `(Cin,Cout,k,k)`        |
| Dense                  | nombre de neurones $m$ | `(m,entrées)`           |

- `valid` signifie sans padding, et `same` conserve la taille à pas 1 avec un remplissage adapté.
- Sur 28 pixels, $(3,1,1)$ conserve 28, tandis que $(3,2,1)$ et $(4,2,1)$ donnent 14.
- Avec $(3,2,1)$, 27 et 28 donnent tous deux 14, donc le retour donne $27+o$ et exige $o=1$ pour 28.
- **Adjonction** · Si la convolution sans biais est $A$, alors $⟨Ax,y⟩=⟨x,A^Ty⟩$, ce qui explique l’échange des canaux.
- $A^TA$ peut perdre de l’information et le réglage de taille ne restaure aucune valeur perdue.
- **Damier** · Quand $k=3,s=2$, les contributions se recouvrent inégalement, d’où l’intérêt de $k=4,s=2$ ou d’une interpolation suivie d’une convolution.
- `F.conv2d` calcule une corrélation croisée sans retourner le noyau, convention qu’un filtre appris peut absorber.
- Les boucles Python cumulent surcoûts d’interprétation et petits accès mémoire, tandis que les bibliothèques vectorisent et parallélisent le calcul.
- **Paramètres avec biais** · $C_{out}(C_{in}k^2+1)$ donne $8(9+1)=80$ contre $(784+1)×8×26²=4\,245\,280$ en dense grâce aux connexions locales et aux poids partagés.

### Reconstruction, débruitage et génération

| Modèle                        | Ce que reçoit le décodeur               | Objectif et limite                                                    |
| ----------------------------- | --------------------------------------- | --------------------------------------------------------------------- |
| Autoencodeur (AE)             | Code déterministe $z=E(x)$              | Reconstruire $x$ sans contrainte sur la distribution des codes        |
| Denoising Autoencoder (DAE)   | $E(\tilde x)$ pour une entrée corrompue | Retrouver $x$ propre, avec une efficacité liée au bruit appris        |
| Variational Autoencoder (VAE) | Échantillon de $q_\phi(z\mid x)$        | Reconstruire et rapprocher les distributions conditionnelles du prior |

- **TP 01** · Le réseau 784 → 256 → 64 → 2 → 64 → 256 → 784 utilise ReLU en interne et une sigmoïde pour les pixels dans $[0,1]$.
- **Fonctions de perte**
  - L’entropie croisée binaire (BCE) vaut $-\sum_i[x_i\log p_i+(1-x_i)\log(1-p_i)]$ par image, puis on moyenne les images.
  - L’erreur quadratique moyenne (MSE) moyenne les carrés des écarts et favorise la moyenne conditionnelle, parfois floue si plusieurs sorties sont plausibles.
- **Question centrale** · Un AE peut décoder certains tirages aléatoires correctement, mais les zones entre ses amas de codes peuvent être peu entraînées.
- Tester séparément la reconstruction sur test, des tirages $z\sim\mathcal N(0,I)$ et l’interpolation $(1-u)z_a+uz_b$ à $u\in[0,1]$.
- Les transitions fluides et l’arithmétique latente sont des observations possibles, sans garantie d’attributs indépendants.

### VAE à covariance diagonale

- L’encodeur fournit $\mu$ et $\ell=\log\sigma^2$ sans contrainte de signe.

$$
z=\mu+e^{\ell/2}\odot\epsilon,\quad \epsilon\sim\mathcal N(0,I)
$$

$$
L=\mathrm{BCE}+\beta D_{KL},\qquad D_{KL}=\tfrac12\sum_j(\mu_j^2+e^{\ell_j}-1-\ell_j)
$$

- La reparamétrisation isole l’aléa et conserve un chemin différentiable vers les deux sorties de l’encodeur.
- La divergence de Kullback-Leibler (KL) est positive ou nulle, asymétrique et nulle ici pour $\mu=0,\ell=0$.
- Une KL presque nulle pour toutes les entrées peut signaler que le décodeur ignore le latent.
- Un poids $\beta$ faible privilégie la reconstruction, un poids excessif risque d’effacer les différences entre images.
- Comparer les BCE avec la même réduction, car seule la perte totale du VAE contient la KL.
- Pour reconstruire de façon déterministe, décoder $\mu$ et pour générer sans entrée, décoder un tirage du prior.

### Débruitage et variantes Keras

- Cibler l’entrée bruitée encouragerait la copie des perturbations.
- Comparer AE et DAE sur les mêmes corruptions avec graine fixée, en incluant $\sigma=0$ et $0{,}8$ hors entraînement.
- Un goulot de 2 dimensions filtre certaines variations mais peut supprimer des détails utiles que 32 dimensions conserveraient.
- Varier le niveau de bruit à l’entraînement améliore la couverture des conditions de test.
- Le notebook Keras cumule bruit gaussien, sel et poivre, Poisson et speckle multiplicatif en gardant chaque paire alignée.
- L’apprentissage ajuste les poids, la validation sélectionne l’époque et le test estime la performance finale.
- L’API séquentielle convient à une chaîne, l’API fonctionnelle aux branches et sorties multiples.
- Le modèle à deux tâches additionne BCE image et entropie croisée catégorielle sur étiquettes entières, avec softmax sur dix classes.
- La version avancée concatène les caractéristiques de l’image bruitée et de sa reconstruction avant la classification.
- Une couche peut déclarer la perte VAE avec `add_loss`, ou un modèle personnalisé redéfinir `compute_loss`.
- L’analyse en composantes principales (ACP) projette les codes en 2D, tandis que la vue en simplexe utilise un barycentre pondéré par softmax.
- **U-Net** · Les concaténations entre échelles correspondantes récupèrent la localisation fine pour le débruitage ou la segmentation sémantique, qui classe chaque pixel.

## 2 · Réseaux antagonistes génératifs — C02 et TP 02

- **Gradient flow**
  - D apprend réel → 1 et faux → 0, puis G vise 1 pour les faux.
  - `BCEWithLogitsLoss` attend les logits bruts sans sigmoid préalable.
  - Étape D → `fake.detach()` bloque le gradient vers G.
  - Étape G → recalculer D(fake) après la mise à jour de D et conserver le chemin vers G.
  - Pour « 2026 », les deux 2 doivent coïncider à bruit et conditions identiques en mode déterministe.

- Un Generative Adversarial Network (GAN) apprend implicitement une distribution en opposant un générateur $G(z)$ à un discriminateur $D(x)$.

$$
\min_G\max_D\;\mathbb E_{x\sim p_r}\log D(x)+\mathbb E_z\log(1-D(G(z)))
$$

- Pour $G$ fixé, $D^*(x)=p_r(x)/(p_r(x)+p_g(x))$ là où le dénominateur est positif.
- À l’optimum de $D$, la valeur vaut $-\log4+2\,\mathrm{JS}(p_r,p_g)$ avec JS pour Jensen-Shannon.
- À distributions égales, $D^*=1/2$ sur leur support, mais un discriminateur sous-entraîné peut aussi répondre au hasard.
- Des supports séparés peuvent saturer la JS et rendre le signal du générateur trop faible.
- La variante non saturante minimise $-\mathbb E\log D(G(z))$ pour renforcer le gradient lorsque les faux sont facilement reconnus.

### Une itération PyTorch

- Avec `BCEWithLogitsLoss`, le discriminateur renvoie des logits bruts.

1. Normaliser les vraies images par $2x-1$ pour correspondre à la sortie `Tanh` de $G$.
2. Pour $D$, annuler ses gradients, calculer la BCE sur réel → 1 et `fake.detach()` → 0, rétropropager et mettre à jour $D$.
3. Pour $G$, annuler ses gradients, recalculer `D(fake)` après la mise à jour avec cible 1, rétropropager et mettre à jour $G$.
4. On peut geler les paramètres de $D$ pendant cette étape en conservant la dérivée par rapport à son entrée.

### Variantes du GAN

| Variante                          | Changement décisif                                                               | Question du TP                                                                                                |
| --------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| GAN dense                         | Perceptron multicouche sur pixels aplatis                                        | Les voisinages et le partage spatial ne sont pas imposés                                                      |
| Deep Convolutional GAN (DCGAN)    | Générateur 1 → 7 → 14 → 28, ReLU puis Tanh, discriminateur stridé avec LeakyReLU | BatchNorm stabilise souvent les activations, sans donner de contrôle sur le chiffre                           |
| GAN conditionnel (cGAN)           | $G(z,y)$ et $D(x,y)$ vérifient la compatibilité image-classe                     | Pour « 2026 », varier $y$ à $z$ fixe suggère un style commun, puis varier $z$ à $y$ fixe explore la diversité |
| Auxiliary Classifier GAN (AC-GAN) | Deux prédictions du discriminateur, source et classe                             | La tête auxiliaire impose une information de classe explicite                                                 |

### Instabilité et Wasserstein

- **Mode collapse** · Des bruits différents donnent peu de sorties distinctes, même si chaque sortie semble nette.
- Sur les huit amas du TP, compter les centres ayant au moins 20 points proches dans un rayon de 0,3 et répéter avec plusieurs graines.
- Adam, lissage des cibles réelles et bruit léger sur les entrées de $D$ sont des pistes de stabilisation.
- La distance de Wasserstein mesure le coût minimal du transport de masse et varie encore lorsque les supports sont disjoints.
- Le critique $C$ du Wasserstein GAN attribue un score réel libre, avec $|C(x)-C(y)|\leq\|x-y\|_2$ pour un critique 1-Lipschitz.
- L’écrêtage des poids limite la capacité du critique, tandis que la pénalité de gradient (GP) agit sur des interpolations $u=ax+(1-a)G(z)$ avec $a$ uniforme sur $[0,1]$.

$$
L_C=\mathbb E C(G(z))-\mathbb E C(x)+\lambda\mathbb E(\|\nabla_u C(u)\|_2-1)^2,\qquad L_G=-\mathbb E C(G(z))
$$

- Le TP utilise cinq pas du critique par pas de $G$, $\lambda=10$ et `create_graph=True` pour différencier la pénalité.
- La GP rapproche localement la norme de 1 sans prouver la contrainte globale.

### Lire les métriques ensemble

| Indicateur                                                                | Interprétation                                                                              | Angle mort                                          |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Moyenne de $\lvert\Delta x\rvert$ du Laplacien                            | Contraste local des contours                                                                | Le bruit peut augmenter le score                    |
| Mini Inception Score (IS) $=\exp(\mathbb E D_{KL}(p(y\mid x)\Vert p(y)))$ | Prédictions confiantes et classes équilibrées, maximum 10 ici                               | Un prototype répété par classe peut suffire         |
| Fréquence maximale                                                        | Environ 10 % si dix classes équilibrées                                                     | Ignore la variété au sein d’une classe              |
| Fréchet Inception Distance (FID)                                          | Plus basse si moyennes et covariances des caractéristiques réelles et générées sont proches | Dépend de l’extracteur, du domaine et de l’effectif |

## 3 · Diffusion et flow matching — TP 03

### Noise prediction vs velocity prediction

| Repère          | Diffusion               | Flow Matching sur segment |
| --------------- | ----------------------- | ------------------------- |
| Temps 0         | Image propre            | Bruit                     |
| Temps final     | Bruit approximatif      | Image                     |
| Cible du réseau | Bruit ajouté ε          | Image − bruit             |
| Génération      | Temps décroissant       | Temps croissant           |
| Réduire les pas | DDIM sur grille réduite | Euler avec plus grand pas |

### Diffusion probabiliste (DDPM, Denoising Diffusion Probabilistic Model)

**Sens du temps** · $x_0$ est l’image propre et $x_T$ est presque gaussien.

1. Construire 1 000 variances $\beta_t$ linéaires de $10^{-4}$ à $0{,}02$, puis $\alpha_t=1-\beta_t$ et $\bar\alpha_t=\prod_{i=1}^t\alpha_i$.
2. Tirer un temps uniforme par image et un bruit normal standard $\epsilon$.
3. Obtenir directement $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$ avec les coefficients de forme $(B,1,1,1)$.
4. Entraîner le U-Net conditionné par le temps et éventuellement la classe à minimiser la MSE entre $\epsilon$ et $\hat\epsilon_\theta(x_t,t,y)$.

- Le rapport signal/bruit vaut $\bar\alpha_t/(1-\bar\alpha_t)$ et une prédiction initiale proche de zéro donne une MSE proche de 1 par composante.
- Au pas 600, $\bar\alpha_t\approx0{,}026$ et au pas 1 000 environ $4×10^{-5}$, mais la disparition visuelle dépend de l’image et du bruit.
- Une longue chaîne rend le départ gaussien plausible et permet de petits pas inverses.
- La moyenne mobile exponentielle (EMA) des poids lisse les fluctuations pour l’échantillonnage.

**Retour DDPM** · Partir de bruit et décroître de $T$ à 1 en appliquant la convention du TP.

$$
x_{t-1}=\frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{\beta_t}{\sqrt{1-\bar\alpha_t}}\hat\epsilon\right)+\sqrt{\beta_t}z
$$

- Tirer $z$ gaussien indépendant sauf au dernier pas où $z=0$ (indice Python 0).
- Quand le signal remonte, la silhouette devient identifiable avant les petits détails des bords.

**DDIM (Denoising Diffusion Implicit Models)** · Réutiliser le prédicteur DDPM sur une grille réduite, sans nouveau bruit pour $\eta=0$.

$$
\hat x_0=\frac{x_t-\sqrt{1-\bar\alpha_t}\hat\epsilon}{\sqrt{\bar\alpha_t}},\qquad
x_s=\sqrt{\bar\alpha_s}\hat x_0+\sqrt{1-\bar\alpha_s}\hat\epsilon,\quad s<t
$$

- Même bruit initial, même condition, même grille et modèle en évaluation donnent la même sortie déterministe.
- En posant $u_t=x_t/\sqrt{\bar\alpha_t}$ et $r_t=\sqrt{(1-\bar\alpha_t)/\bar\alpha_t}$, on obtient $u_s=u_t+(r_s-r_t)\hat\epsilon$, un pas d’Euler en $r$.
- Des sauts trop grands accumulent les erreurs du prédicteur.

**Classifier-Free Guidance (CFG)** · Remplacer 10 % des labels par la classe vide 10 pendant l’entraînement.

$$
f_w=f_\varnothing+w(f_c-f_\varnothing)
$$

- $w=0$ donne une image inconditionnelle apprise, $w=1$ la sortie conditionnelle seule, et $w>1$ renforce l’adhésion à la classe au risque d’uniformiser les styles.
- DDIM 50 pas avec $w=4$ coûte 100 évaluations contre 1 000 pour DDPM à $w=1$ dans le code du TP.
- En diffusion latente, passer de $512×512×3$ à $64×64×4$ divise le nombre de valeurs par 48 et les sites spatiaux par 64.
- Le texte encodé et le texte vide remplacent la classe et son label vide, puis le décodeur VAE reconstruit les pixels.

### Conditional Flow Matching (CFM)

**Attention à l’inversion** · Ici $x_0$ est le bruit et $x_1$ l’image, avec $t$ uniforme sur $[0,1]$.

$$
x_t=(1-t)x_0+tx_1,\qquad v^*=x_1-x_0,\qquad L=\mathbb E\|v_\theta(x_t,t)-v^*\|^2
$$

- La génération résout l’équation différentielle ordinaire (EDO) $\dot x=v_\theta(x,t)$ par $N$ pas $x\leftarrow x+v_\theta(x,i/N)/N$.
- Des segments d’entraînement droits peuvent donner des trajectoires courbes, car le réseau moyenne les vitesses compatibles avec $(x_t,t)$.
- Pour des paires indépendantes à $t=0$, $v(x,0)\approx\mathbb E[x_1]-x$, donc un seul grand pas ramène les deux lunes vers leur centre ou produit un chiffre moyen flou.
- Avec plusieurs pas, le champ est réévalué et peut séparer progressivement les modes.
- **Conversion** · $x_0=x_t-tv$, $x_1=x_t+(1-t)v$ et $x_1=(x_t-(1-t)\hat\epsilon)/t$ si $\hat\epsilon$ estime le bruit initial.
- La dernière expression amplifie l’erreur par $(1-t)/t$ près de zéro, ce qu’évite la conversion par la vitesse.

### Reflow

- Générer $x'_1$ avec un premier champ à plusieurs pas, conserver son bruit initial associé, puis réentraîner avec la même MSE sur ces paires couplées.

- $S$ moyenne $\|v(x_t,t)-(x_{\mathrm{fin}}-x_{\mathrm{départ}})\|^2$ sur les trajectoires et les temps.
- L’écart à la corde compare les positions à l’interpolation entre extrémités, tandis que $S$ compare les vitesses.
- Un $S$ plus faible favorise la génération en 1 à 4 pas, au prix du calcul des paires et d’un second apprentissage qui peut reproduire les défauts du premier modèle.
- Pour départager DDIM et CFM à faible budget, comparer les courbes à nombre d’évaluations égal, la fidélité et les styles, sans supposer un gagnant universel.

### Exemple de calcul du budget de guidage

- Pour 30 pas avec $w=4$, calculer deux prédictions par pas → 60 évaluations.
- Pour 20 pas avec $w=1$, la prédiction conditionnelle suffit → 20 évaluations.
- Les deux phases coûtent donc 80 évaluations pour 50 pas.

### Devoir sur l’augmentation de données

- Comparer VAE et GAN conditionnels, diffusion et flow matching sur 600 vrais exemples complétés par 600 synthétiques.
- Contrôler par 600 réels seuls et par 600 réels dupliqués, avec validation séparée et test réel intact.
- **Critères d’évaluation**
  - **Utilité** · Calculer le gain de précision test face à la duplication sur trois graines et examiner la dispersion avant de conclure.
  - **Fidélité** · Le juge vérifie l’accord avec la classe demandée, sans mesurer à lui seul réalisme ou diversité.
  - **Nouveauté** · Diviser la distance moyenne synthétique → plus proche voisin du train par la distance moyenne de référence réel inédit → train.
- Interpréter le ratio de nouveauté
  - Très bas → risque de copies.
  - Très haut → artefacts possibles.
  - Quasi-copie → distance inférieure à la moitié de la moyenne de référence.
- Contrôler aussi la diversité intra-classe et le coût, puis retester en variant la taille du train ou en filtrant les exemples peu fiables.

## 4 · Transformers et grands modèles de langage (LLM) — TP 04

### Transformer shapes

| Objet      | Forme par tête | Rôle                           |
| ---------- | -------------- | ------------------------------ |
| Query Q    | T × dₖ         | Ce que cherche chaque token    |
| Key K      | T × dₖ         | Ce que chaque token propose    |
| Value V    | T × dᵥ         | Information transmise          |
| Scores QKᵀ | T × T          | Compatibilités entre positions |
| Sortie     | T × dᵥ         | Somme pondérée des valeurs     |

- **Causal mask · Avant softmax**

```text
       A    B    C
A      0   −∞   −∞
B      0    0   −∞
C      0    0    0
```

- **Fuite de cible** — Sans masque, la position A voit déjà le B qu’elle doit prédire.
- **Coût** — 128 → 256 tokens donne 16 384 → 65 536 scores par tête.

### Du texte à l’attention

- Dans un réseau récurrent (RNN), les produits successifs de dérivées peuvent réduire le gradient à $10^{-20}$ sur 100 pas.
- Les portes d’un Long Short-Term Memory (LSTM) aident à conserver l’état tout en gardant une dépendance séquentielle.
- L’attention relie deux positions autorisées en une couche et parallélise l’entraînement sur processeur graphique, mais sa matrice croît en $T^2$.
- Un échec du LSTM à budget fixé justifie de tester plus d’itérations avant de conclure sur sa capacité.
- Un vecteur one-hot identifie un token, un embedding appris est dense, puis les blocs le contextualisent selon les voisins.
- Byte Pair Encoding (BPE) fusionne la paire adjacente la plus fréquente, remplace ses occurrences puis recompte.
- Le corpus détermine les fusions, donc à sens égal le coût et la fenêtre consommée peuvent varier selon la langue.
- Un token peut couvrir plusieurs lettres, ce qui complique leur comptage, et diviser la longueur par deux divise par quatre les scores d’attention.

$$
Q=XW_Q,\quad K=XW_K,\quad V=XW_V,\qquad A=\mathrm{softmax}_{\rm ligne}(QK^\top/\sqrt{d_k}+M),\qquad H=AV
$$

- **Requête, clé, valeur** · La requête cherche, la clé décrit ce qui correspond et la valeur transporte le contenu.
- $A_{ij}$ pondère la contribution de la valeur $j$ à la position $i$, par exemple ligne « elle », colonne « souris ».
- Avec $Q=K=X$, les scores bruts sont symétriques avant masque, mais le softmax par ligne peut briser cette symétrie.
- Pour des composantes indépendantes centrées de variance 1, le produit scalaire a une variance $d_k$ et un écart-type $\sqrt{d_k}$.
- La division évite un softmax presque saturé aux faibles gradients.
- Le masque causal met $-\infty$ pour $j>i$ avant softmax et 0 ailleurs afin d’empêcher la fuite de la cible.
- Avec $h$ têtes de taille $d/h$, calculer en parallèle, concaténer puis projeter avec $W_O$.
- La matrice explicite en 16 bits pour 100 000 tokens coûte $2×10^{10}$ octets, soit 20 Go par tête et par couche.
- L’encodage positionnel appris ou sinusoïdal renseigne sur l’ordre que l’attention bidirectionnelle seule ne distingue pas.
- Pour la position $p$, les indices $2i$ et $2i+1$ utilisent sinus et cosinus de $p/10000^{2i/d}$.

### Entraîner et utiliser un Generative Pre-trained Transformer (GPT)

1. Additionner embeddings des tokens et des positions.
2. Appliquer le bloc pré-normalisé $u=x+\mathrm{Attention}(\mathrm{LN}(x))$, puis $y=u+\mathrm{FFN}(\mathrm{LN}(u))$.
3. Répéter les blocs puis appliquer LayerNorm et une projection vers le vocabulaire, soit des logits $(B,T,V)$.
4. Minimiser l’entropie croisée sur cibles décalées, par exemple ABC → BCD pour le segment ABCD.
5. À l’inférence, sélectionner les derniers logits, choisir un token, l’ajouter et recommencer en respectant la fenêtre de contexte.

- LayerNorm normalise les composantes de chaque token et les résidus fournissent un chemin direct au gradient.
- **Paramètres par bloc, hors biais et normalisations**
  - Attention → environ $4d^2$ poids pour les projections.
  - Feed-forward network (FFN) → environ $8d^2$ poids pour $d→4d→d$ avec activation GELU.
  - Répartition → un tiers pour l’attention, deux tiers pour le FFN.
- Le bigramme ne lit qu’un caractère contre jusqu’à 128 pour le mini-GPT, ce qui permet de mieux apprendre orthographe, style et dépendances.
- Comparer les pertes de validation à tokenisation identique, et suspecter un surapprentissage si la validation remonte pendant que la perte train baisse.

| Décodage           | Décision                                                                  | Conséquence                                          |
| ------------------ | ------------------------------------------------------------------------- | ---------------------------------------------------- |
| Greedy             | Maximum à chaque pas                                                      | Déterministe, répétitions possibles                  |
| Température $\tau$ | Softmax des logits divisés par $\tau>0$                                   | Petit → presque greedy, grand → proche de l’uniforme |
| Top-k              | Garder les $k$ meilleurs puis renormaliser                                | Nombre fixe même si le premier domine                |
| Top-p              | Garder le plus petit préfixe trié de masse au moins $p$ puis renormaliser | Peu de candidats si concentré, beaucoup si plat      |

- Le top-5 affiché décrit les candidats du prochain pas et ne force pas le décodeur à les utiliser.
- GPT-2 dispose d’un corpus et d’une capacité supérieurs au mini-GPT Shakespeare, mais sa cohérence ne garantit ni vérité ni accès à un document privé.
- **Diffusion Transformer (DiT)** · Une image $H×W$ fournit $HW/P^2$ patchs carrés de côté $P$ si les dimensions sont divisibles.
- Tous les patchs bruités sont disponibles simultanément pour prédire le bruit, donc aucun masque causal n’est nécessaire.

## 5 · Adapter un LLM — TP 05

### Prompting, retrieval et fine-tuning

| Symptôme                             | Action                        | Vérification                             |
| ------------------------------------ | ----------------------------- | ---------------------------------------- |
| Réponse mal formatée                 | Prompt avec exemples          | Valider la syntaxe et le fond séparément |
| Fait absent du contexte              | Inspecter le retrieval        | Source attendue dans le top k ?          |
| Bonne source, mauvaise réponse       | Contraindre la génération     | Exiger preuve, citation ou abstention    |
| Référence produit exacte             | Recherche lexicale            | Le code précis ressort-il ?              |
| Reformulation sémantique             | Embeddings et recherche dense | Tester plusieurs paraphrases             |
| Style stable sur de nombreux tickets | Supervised Fine-Tuning (SFT)  | Mesurer sur tickets jamais vus           |
| Stock actuel ou calcul               | Appeler un outil              | Vérifier le résultat retourné            |

### Zéphyr — choisir une méthode pour un service de support fictif

| Besoin chez Zéphyr                      | Intervention                                                | Contrôle                                 |
| --------------------------------------- | ----------------------------------------------------------- | ---------------------------------------- |
| Réponse structurée                      | Prompt avec rôle, consigne, règles et format                | Valider le JSON et les champs séparément |
| Notice privée ou tarif modifiable       | Retrieval-Augmented Generation (RAG)                        | Vérifier extrait, citation et date       |
| Convention métier récurrente            | Ajustement supervisé si les consignes restent insuffisantes | Tester des formulations inédites         |
| Calcul exact ou état actuel de commande | Appeler une calculatrice ou une base via un outil           | Vérifier le résultat retourné            |

- Un modèle instruct a déjà appris à suivre des consignes, mais peut inventer des faits plausibles sur le T300 fictif.
- Comparer consigne seule (zero-shot), deux exemples (few-shot) et règle explicite sur les mêmes tickets.
- Une panne sans situation pressante reste d’urgence basse, même si le mot « panne » suggère intuitivement le contraire.

### Diagnostiquer un RAG

1. Découper les documents en conservant les sources et avancer de taille moins chevauchement.
2. Éviter les fragments trop courts qui perdent le contexte et les fragments trop longs qui diluent la réponse.
3. Encoder la requête et les passages puis les classer par cosinus $q^\top k/(\|q\|\|k\|)$, égal au produit scalaire après normalisation.
4. Fournir les meilleurs extraits balisés, demander une citation et prévoir « Je ne sais pas » si la preuve manque.
5. Contrôler les refus sur des questions sans réponse, car le classement renvoie des voisins même hors sujet.

- **Recherche et fusion des résultats**
  - **TF-IDF** (Term Frequency–Inverse Document Frequency) favorise les termes rares exacts comme E42, tandis que les embeddings denses rapprochent des paraphrases.
  - **Reciprocal Rank Fusion (RRF)** additionne $1/(c+rang)$ dans les listes où le passage apparaît, avec rang initial 1, sans comparer directement des scores hétérogènes.
- Un hybride peut rétrograder un bon résultat et doit être évalué sur les mêmes questions.
- **Recall@k du TP** · Fraction des questions dont au moins un des $k$ passages provient du document attendu.
- Si la preuve manque, vérifier indexation, découpage et classement, puis si elle est présente, examiner la consigne et la fidélité de la réponse.
- L’analogie avec l’attention associe question à $Q$, vecteurs des passages à $K$ et textes à $V$, avec sélection discrète des meilleurs voisins.
- Un index FAISS (Facebook AI Similarity Search) à produit scalaire sur vecteurs normalisés reproduit le cosinus en recherche exacte.
- Pour un prix modifié, remplacer les anciens passages et actualiser leurs vecteurs dans l’index.

### Fine-tuning, mémoire et adaptation de faible rang

**Low-Rank Adaptation (LoRA)** · Geler $W_0$ de forme $m×n$, puis apprendre $A$ de forme $r×n$ et $B$ de forme $m×r$.

$$
W'=W_0+(\alpha/r)BA,\qquad N_{\rm entraînable}=r(m+n)
$$

- Dans le TP, les projections de requêtes et de valeurs utilisent $r=8$, $\alpha=16$, soit un facteur 2.
- Initialiser $A$ aléatoirement et $B=0$ conserve la sortie initiale et permet à $B$ de recevoir un gradient.
- Avec les deux matrices nulles, chaque gradient contient l’autre facteur nul et l’apprentissage reste bloqué.
- Fusionner une fois la correction dans la base pour l’inférence ou stocker plusieurs petits adaptateurs interchangeables.

| Entraînement pour $N$ poids et fraction $f$ ajoutée | Octets hors activations | 7 milliards, $f=1\%$ |
| --------------------------------------------------- | ----------------------- | -------------------- |
| Complet avec Adam                                   | $16N$                   | 112 Go               |
| LoRA, base 16 bits                                  | $(2+16f)N$              | 15,12 Go             |
| Quantized LoRA (QLoRA), base 4 bits                 | $(0{,}5+16f)N$          | 4,62 Go              |

- Le modèle de 0,5 milliard demande environ 8 Go en complet selon cette estimation, avec une marge à prévoir pour les activations et les allocations temporaires.
- Le Supervised Fine-Tuning (SFT) applique le gabarit de chat et marque les labels du prompt par `-100` pour limiter la perte à la réponse tout en conservant le contexte.
- Mesurer avant et après le taux de JSON valide et l’exactitude conjointe catégorie-urgence, puis tester hors gabarits et sur une question générale.
- LoRA protège les poids initiaux et permet de désactiver l’adaptateur, mais les performances générales peuvent baisser lorsqu’il est actif.
- **Préférences humaines**
  - Reinforcement Learning from Human Feedback (RLHF) → modèle de récompense.
  - Direct Preference Optimization (DPO) → paires préférée / rejetée.

**Agents** — Le TP 05 annonce le Model Context Protocol (MCP), mais le notebook fourni s’arrête au fine-tuning.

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
