# IA générative · Examen blanc écrit

**20 points · 10 questions ouvertes de 2 points** · Rédiger les réponses et les calculs avant de déplier les corrections.

- Les questions 1 à 5 reprennent les questions des TP, parfois regroupées ou reformulées.
- Les questions 6 à 10 sont des applications originales.
- Les questions 11 à 30 servent à réviser hors barème.

## A · Questions des TP — 10 points

### Q1

**TP 01 · Exercice B**

- Un encodeur utilise une convolution de noyau 3, pas 2, padding 1 sur une image 28 × 28.
- Pourquoi faut-il un output_padding au retour ?
- La transposée inverse-t-elle la convolution ?
- Que vérifie l’expérience d’adjonction ?

<details>
<summary>Voir correction</summary>

- La sortie mesure 14, le retour 27 sans correction et 28 avec o = 1.
- La transposée est l’adjointe.

[Correction détaillée](practice-solution.md#q1)

</details>

### Q2

**TP 02 · Exercices 2.1 et 4.3**

- Pourquoi utiliser fake.detach() pour D mais pas pour G ?
- Pour générer « 2026 » avec un cGAN, que contrôle-t-on en gardant le même bruit pour les quatre chiffres ?

<details>
<summary>Voir correction</summary>

- D apprend sur des faux détachés.
- G a besoin du gradient à travers D.
- Les classes fixent le contenu et le bruit influence le style.

[Correction détaillée](practice-solution.md#q2)

</details>

### Q3

**TP 03 · Guidage et question 2.1**

- Avec f = f_vide + w(f_classe − f_vide), pourquoi w = 0 donne-t-il un chiffre ?
- Compter les évaluations pour DDIM à 50 pas et w = 4, puis DDPM à 1 000 pas et w = 1.
- Sur les deux lunes, pourquoi un pas d’Euler donne-t-il une boule ?

<details>
<summary>Voir correction</summary>

- La branche vide a appris les chiffres sans label.
- Les coûts sont 100 et 1 000 évaluations.
- La vitesse initiale ramène les points vers la moyenne.

[Correction détaillée](practice-solution.md#q3)

</details>

### Q4

**TP 04 · Partie 1, questions 1 et 5**

- Pourquoi la perte peut-elle être excellente si on retire le masque causal à l’entraînement alors que la génération échoue ?
- Calculer la mémoire d’une matrice explicite de 100 000 tokens en float16, à 2 octets par valeur, par tête et par couche.

<details>
<summary>Voir correction</summary>

- Le réseau peut lire la cible future.
- Il faut 20 Go décimaux.

[Correction détaillée](practice-solution.md#q4)

</details>

### Q5

**TP 05 · Partie 2, questions 2 et 3**

- Pourquoi initialiser B à zéro et A aléatoirement dans LoRA ?
- Que se passe-t-il si les deux sont nulles ?
- Pourquoi mettre les labels du prompt à −100 en SFT ?

<details>
<summary>Voir correction</summary>

- La correction initiale est nulle et B peut apprendre.
- Deux facteurs nuls bloquent les gradients.
- Le prompt reste visible mais exclu de la perte directe.

[Correction détaillée](practice-solution.md#q5)

</details>

## B · Applications inédites — 10 points

### Q6

**Latent et généralisation**

- Sur test, un AE obtient 79 de BCE par image.
- Un VAE obtient 83 de BCE et 3 de KL avec β = 2.
- Pour une coordonnée, μ = 2 et logvar = 0.
- Calculer la perte totale du VAE et la KL de cette coordonnée.
- Quel modèle reconstruit mieux et comment comparer la génération ?

<details>
<summary>Voir correction</summary>

- 89 au total, dont une KL brute de 2 pour cette coordonnée.
- L’AE reconstruit mieux selon la BCE.

[Correction détaillée](practice-solution.md#q6)

</details>

### Q7

**Critique et diversité**

- Un critique donne en moyenne 3 sur le réel et 1 sur les faux.
- Toutes les normes de gradient sur les interpolations valent 1,5 et λ = 10.
- Calculer les pertes minimisées par le critique et G.
- Le générateur répète un prototype par classe avec des classes équilibrées et reconnues avec certitude.
- Que vaut le mini-IS sur dix classes ?

<details>
<summary>Voir correction</summary>

- L_C = 0,5 et L_G = −1.
- Le mini-IS atteint 10 malgré les répétitions.

[Correction détaillée](practice-solution.md#q7)

</details>

### Q8

**Deux conventions temporelles**

- En diffusion, ᾱ = 0,36, le pixel propre vaut 1 et le bruit vaut −0,5.
- Calculer le pixel bruité et le rapport signal/bruit.
- En flow matching linéaire, reprendre −0,5 comme départ et 1 comme arrivée.
- Calculer la position à t = 0,4 et la vitesse cible.

<details>
<summary>Voir correction</summary>

- En diffusion, 0,2 et 0,5625.
- En flow matching, 0,1 et 1,5.

[Correction détaillée](practice-solution.md#q8)

</details>

### Q9

**Attention et décodage**

- À la deuxième position, les trois produits scalaires bruts valent [0, 2 ln(3), 12], avec d_k = 4 et masque causal.
- Les valeurs scalaires sont [2, 6, 100].
- Calculer les poids puis la sortie.
- Pour une distribution de tokens [0,82, 0,10, 0,08], comparer top-2 et top-p avec p = 0,8.

<details>
<summary>Voir correction</summary>

- Poids (0,25, 0,75, 0), sortie 5.
- Top-2 conserve deux tokens et top-p un seul.

[Correction détaillée](practice-solution.md#q9)

</details>

### Q10

**Support Zéphyr**

- Sur 12 questions, le bon document apparaît au premier rang 7 fois et aux rangs 2 ou 3 trois fois supplémentaires.
- Le passage [tarifs] indique 19 € la sonde, 4,90 € de port, port offert dès 40 €.
- Le système répond « 19 € livré » pour une sonde alors que le passage est présent.
- Calculer les deux recalls, corriger la réponse et localiser la panne.

<details>
<summary>Voir correction</summary>

- Recall@1 ≈ 58,3 %, recall@3 ≈ 83,3 %.
- Une sonde livrée coûte 23,90 € [tarifs].

[Correction détaillée](practice-solution.md#q10)

</details>

## C · Banque complémentaire des TP

### Q11

**TP 01 · Exercice A**

- Combien de paramètres ont Conv2d(1,8,3) et une couche dense 28² → 8 × 26² avec biais ?
- Faut-il retourner le noyau pour reproduire PyTorch ?

<details>
<summary>Voir correction</summary>

80 contre 4 245 280, sans retournement.

[Correction détaillée](practice-solution.md#q11)

</details>

### Q12

**TP 01 · Exercice B**

- D’où vient le damier pour k = 3 et s = 2 ?
- Donner deux remèdes.

<details>
<summary>Voir correction</summary>

Le nombre de contributions par pixel varie selon la position.

[Correction détaillée](practice-solution.md#q12)

</details>

### Q13

**TP 01 · Sections 3 à 6**

- Pourquoi produire logvar et isoler ε ?
- Une KL quasi nulle prouve-t-elle que le VAE génère bien ?

<details>
<summary>Voir correction</summary>

La variance reste positive, l’échantillonnage différentiable et une KL faible peut signaler un latent ignoré.

[Correction détaillée](practice-solution.md#q13)

</details>

### Q14

**TP 01 · DAE facultatif**

- Pourquoi cibler x propre ?
- Comment tester si un goulot de taille 2 est préférable à 32 pour plusieurs intensités de bruit ?

<details>
<summary>Voir correction</summary>

- La cible propre pénalise le bruit recopié.
- Comparer la BCE à bruit identique.

[Correction détaillée](practice-solution.md#q14)

</details>

### Q15

**TP 02 · Parties 2 et 3**

- Pourquoi un réseau dense est-il mal adapté aux images ?
- Retirer BatchNorm permet-il de choisir le chiffre généré ?

<details>
<summary>Voir correction</summary>

- Les convolutions partagent des filtres locaux.
- Le choix du chiffre exige un conditionnement explicite dans ce TP.

[Correction détaillée](practice-solution.md#q15)

</details>

### Q16

**TP 02 · Partie 5**

- Pourquoi le critique n’a-t-il pas de sigmoïde ?
- En quel sens la GP impose-t-elle la contrainte 1-Lipschitz ?

<details>
<summary>Voir correction</summary>

C donne un score libre et la pénalité encourage des gradients de norme proche de 1 sur les points testés.

[Correction détaillée](practice-solution.md#q16)

</details>

### Q17

**TP 02 · Partie 6**

- Peut-on conclure avec netteté et mini-IS seuls ?
- Qu’apporte le FID ?

<details>
<summary>Voir correction</summary>

- Les deux scores peuvent récompenser du bruit ou des prototypes répétés.
- Le FID ajoute une référence réelle.

[Correction détaillée](practice-solution.md#q17)

</details>

### Q18

**TP 03 · Questions 1.1 et 1.2**

- On relève ᾱ ≈ 0,026 au pas 600 et 0,00004 au pas 1 000.
- Comment interpréter ces valeurs et l’ordre d’apparition des détails au retour ?

<details>
<summary>Voir correction</summary>

- Le poids du signal passe d’environ 0,16 à 0,0063.
- La forme globale apparaît généralement avant les contours fins.

[Correction détaillée](practice-solution.md#q18)

</details>

### Q19

**TP 03 · Diffusion latente**

- Quel gain entre 512 × 512 × 3 et 64 × 64 × 4 ?
- Que représentent c et la condition vide dans les deux expériences ?

<details>
<summary>Voir correction</summary>

- 48 fois moins de valeurs.
- Classe ou texte encodé, face à un label vide ou à un texte vide.

[Correction détaillée](practice-solution.md#q19)

</details>

### Q20

**TP 03 · Questions 2.2 à 2.5**

- Après reflow, S passe de 0,40 à 0,06 sur un exemple fictif.
- Pourquoi la même perte donne-t-elle un résultat différent ?
- Quel coût et quel risque subsistent ?

<details>
<summary>Voir correction</summary>

Les paires changent et les vitesses sont plus proches de la vitesse moyenne de chaque trajet.

[Correction détaillée](practice-solution.md#q20)

</details>

### Q21

**TP 03 · Synthèse**

- Pour x_t = (1 − t)x₀ + tx₁ et v = x₁ − x₀, retrouver les deux extrémités.
- Pourquoi prédire le bruit initial peut-il être instable près de t = 0 ?

<details>
<summary>Voir correction</summary>

- x₀ = x_t − tv et x₁ = x_t + (1 − t)v.
- L’erreur sur le bruit est amplifiée près de zéro.

[Correction détaillée](practice-solution.md#q21)

</details>

### Q22

**TP 03 · Devoir 3.1 à 3.4**

- Exemple fictif sur trois graines.
- Le contrôle dupliqué obtient 91,0 ± 0,7 % et le modèle augmenté 91,3 ± 0,8 %.
- Le ratio de nouveauté vaut 0,2 avec un excellent juge.
- Peut-on affirmer que l’augmentation fonctionne ?

<details>
<summary>Voir correction</summary>

Le gain de 0,3 point est incertain et la proximité du train mérite un contrôle.

[Correction détaillée](practice-solution.md#q22)

</details>

### Q23

**TP 04 · Partie 0**

- Comment expliquer un gradient de 10⁻²⁰ à 100 pas ?
- Comment le Transformer peut-il être plus rapide malgré son coût quadratique ?

<details>
<summary>Voir correction</summary>

- Le produit de dérivées peut s’évanouir.
- Les positions de l’attention se calculent en parallèle.

[Correction détaillée](practice-solution.md#q23)

</details>

### Q24

**TP 04 · Partie 1**

Pourquoi trois projections, une division par √d_k et un encodage positionnel ?

<details>
<summary>Voir correction</summary>

Séparer recherche et contenu, éviter la saturation et représenter l’ordre.

[Correction détaillée](practice-solution.md#q24)

</details>

### Q25

**TP 04 · Partie 2**

- Pour d = 128, compter les poids des projections d’attention et du FFN d → 4d → d hors biais.
- Quel risque à supprimer les résidus dans 48 blocs ?

<details>
<summary>Voir correction</summary>

- 65 536 contre 131 072.
- Le chemin direct du gradient disparaît.

[Correction détaillée](practice-solution.md#q25)

</details>

### Q26

**TP 04 · Parties 2 et 3**

- Pourquoi un mini-GPT peut-il inventer des mots au style de Shakespeare ?
- Que conclure si sa perte train baisse mais que celle de validation remonte ?

<details>
<summary>Voir correction</summary>

Il apprend des régularités de caractères et peut surapprendre le corpus.

[Correction détaillée](practice-solution.md#q26)

</details>

### Q27

**TP 04 · Partie 4**

- Une image 512 × 512 est compressée en grille 64 × 64 avant des patchs 2 × 2.
- Combien de tokens reste-t-il et pourquoi le DiT n’a-t-il pas de masque causal ?

<details>
<summary>Voir correction</summary>

1 024 tokens et une vue globale de l’image bruitée.

[Correction détaillée](practice-solution.md#q27)

</details>

### Q28

**TP 05 · Partie 0**

- Un ticket dit « Mon T300 est en panne, rien ne presse ».
- La règle interne réserve l’urgence haute aux situations pressantes.
- Que comparer avant tout entraînement ?

<details>
<summary>Voir correction</summary>

- Tester consigne seule, exemples et règle explicite.
- L’urgence attendue est basse.

[Correction détaillée](practice-solution.md#q28)

</details>

### Q29

**TP 05 · Partie 1**

- Pourquoi comparer TF-IDF, dense et hybride sur « E42 » et sur une paraphrase sans le code ?
- Quel lien avec Q, K et V ?

<details>
<summary>Voir correction</summary>

Le lexical favorise le code, le dense le sens et la fusion combine les rangs.

[Correction détaillée](practice-solution.md#q29)

</details>

### Q30

**TP 05 · Partie 2**

- Avec 7 milliards de poids et 1 % d’adaptateurs, calculer la mémoire hors activations si l’entraînement coûte 16 octets par poids ajusté et la base gelée 2 ou 0,5 octet.
- Que conclure pour une carte de 16 Go ?

<details>
<summary>Voir correction</summary>

Complet 112 Go, LoRA 15,12 Go et QLoRA 4,62 Go.

[Correction détaillée](practice-solution.md#q30)

</details>

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
