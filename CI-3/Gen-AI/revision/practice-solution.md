# IA générative · Corrigé de l’examen blanc

- Pour les questions 1 à 10, attribuer un point par étape justifiée.
- Les questions suivantes proposent des réponses types hors barème.

## A · Questions des TP — 10 points

### Q1

**TP 01 · Exercice B**

1. Calculer ⌊(28 + 2 − 3)/2⌋ + 1 = 14 puis (14 − 1) × 2 − 2 + 3 = 27.
   - Le réglage 1 sélectionne 28 parmi les tailles compatibles.
2. Vérifier ⟨Ax,y⟩ = ⟨x,Aᵀy⟩ sans biais et avec les mêmes poids.
   - Les tailles 27 et 28 donnent toutes deux 14 et le sous-échantillonnage peut perdre des valeurs.

[Retour à la question](practice-statement.md#q1)

### Q2

**TP 02 · Exercices 2.1 et 4.3**

1. L’étape D compare vrais et faux sans accumuler de gradient dans G.
   - Pour G, recalculer D(G(z)) avec cible réelle et laisser la dérivée traverser D jusqu’à G.
2. Utiliser les classes 2, 0, 2, 6 avec le même z puis répéter avec des z différents.
   - Vérifier la cohérence du style sans supposer une séparation parfaite.

[Retour à la question](practice-statement.md#q2)

### Q3

**TP 03 · Guidage et question 2.1**

1. Le remplacement aléatoire des labels entraîne la branche vide.
   - À w = 4 il faut deux prédictions par pas, à w = 1 la conditionnelle suffit.
2. Pour des extrémités indépendantes, la vitesse optimale à t = 0 vaut E[x₁] − x₀.
   - Un pas de durée 1 donne donc E[x₁], alors que plusieurs petits pas réévaluent le champ.

[Retour à la question](practice-statement.md#q3)

### Q4

**TP 04 · Partie 1, questions 1 et 5**

1. Avec ABC en entrée et BCD en cible, la position A peut lire B à droite.
   - En génération B n’existe pas encore, d’où la nécessité de masquer les colonnes futures avant softmax.
2. Il y a 100 000² = 10 milliards de scores.
   - Multiplier par 2 donne 20 milliards d’octets, avant les autres tenseurs.

[Retour à la question](practice-statement.md#q4)

### Q5

**TP 05 · Partie 2, questions 2 et 3**

1. Pour BA, le gradient de B contient Aᵀ et celui de A contient Bᵀ.
   - Deux matrices aléatoires changeraient la sortie dès le départ et deux matrices nulles empêcheraient toute première mise à jour.
2. L’entropie croisée ignore les cibles −100.
   - Le modèle utilise le ticket comme contexte et apprend à générer la réponse sans consacrer une partie de la perte à reproduire le ticket.

[Retour à la question](practice-statement.md#q5)

## B · Applications inédites — 10 points

### Q6

**Latent et généralisation**

1. La perte est 83 + 2 × 3 = 89.
   - La contribution vaut (2² + exp(0) − 1 − 0)/2 = 2, déjà incluse dans les 3.
2. Comparer 79 à 83 à réduction identique.
   - Décoder les mêmes tirages normaux, vérifier qualité et diversité et examiner des interpolations, car la BCE ne teste que les codes issus de vraies images.

[Retour à la question](practice-statement.md#q6)

### Q7

**Critique et diversité**

1. La pénalité pondérée vaut 10 × (1,5 − 1)² = 2,5.
   - Calculer 1 − 3 + 2,5 = 0,5 puis −E[C(faux)] = −1.
2. Chaque prédiction certaine face à une marginale uniforme donne une KL de ln(10), donc exp(ln(10)) = 10.
   - Examiner les distances entre exemples d’une même classe pour détecter les répétitions.

[Retour à la question](practice-statement.md#q7)

### Q8

**Deux conventions temporelles**

1. Les coefficients sont √0,36 = 0,6 et √0,64 = 0,8.
   - Le pixel vaut 0,6 − 0,4 = 0,2 et le rapport vaut 0,36/0,64.
2. Le départ est maintenant le bruit.
   - La position vaut 0,6 × (−0,5) + 0,4 × 1 = 0,1 et la vitesse est 1 − (−0,5) = 1,5.

[Retour à la question](practice-statement.md#q8)

### Q9

**Attention et décodage**

1. Diviser par 2 puis interdire le futur donne (0, ln(3), −∞).
   - Les exponentielles sont 1, 3 et 0.
   - La somme pondérée vaut (2 + 18)/4 = 5.
2. Top-2 renormalise 0,82 et 0,10 par leur somme 0,92.
   - Le premier token suffit déjà à franchir 0,8 et reçoit toute la masse après top-p.

[Retour à la question](practice-statement.md#q9)

### Q10

**Support Zéphyr**

1. Diviser les 7 succès immédiats puis les 10 succès cumulés par 12.
   - Les deux questions restantes n’ont pas le document attendu parmi les trois premiers.
2. 19 € est inférieur à 40 €, donc ajouter 4,90 €.
   - La preuve est disponible, il faut vérifier l’application de la règle et le calcul à la génération, éventuellement avec une calculatrice.

[Retour à la question](practice-statement.md#q10)

## C · Banque complémentaire des TP

### Q11

**TP 01 · Exercice A**

1. Compter 8 filtres de 9 poids et un biais chacun.
   - En dense, chacune des 5 408 sorties reçoit 784 poids et un biais.
2. La corrélation croisée réutilise le même filtre local partout.
   - Un noyau appris peut s’adapter à la convention de retournement.

[Retour à la question](practice-statement.md#q11)

### Q12

**TP 01 · Exercice B**

1. Le pas 2 place des blocs de largeur 3, créant alternativement des zones simples et doubles sur chaque axe.
2. Essayer k = 4 pour s = 2 ou redimensionner par interpolation avant une convolution à pas 1.

[Retour à la question](practice-statement.md#q12)

### Q13

**TP 01 · Sections 3 à 6**

1. Calculer σ = exp(logvar/2), puis z = μ + σε.
   - Le bruit est indépendant des paramètres et la dérivée passe par μ et σ.
2. Si toutes les distributions se confondent avec le prior, le code distingue peu les entrées.
   - Tester la sensibilité au latent et comparer reconstructions et générations.

[Retour à la question](practice-statement.md#q13)

### Q14

**TP 01 · DAE facultatif**

1. Entraîner les deux architectures sur les mêmes paires et ajouter un AE standard témoin.
   - Rejouer exactement les mêmes corruptions du test.
2. Tracer la BCE par image à σ = 0, au niveau appris et à 0,8.
   - Un code trop petit peut lisser les détails.
   - Varier σ à l’entraînement pour mieux couvrir le test.

[Retour à la question](practice-statement.md#q14)

### Q15

**TP 02 · Parties 2 et 3**

1. Un réseau dense doit apprendre les relations spatiales avec beaucoup de paramètres.
   - Une convolution applique le même détecteur à plusieurs positions.
2. Comparer les courbes et sorties à graines contrôlées avec et sans normalisation.
   - La normalisation agit sur les activations, seule l’introduction du label donne ici un contrôle direct.

[Retour à la question](practice-statement.md#q15)

### Q16

**TP 02 · Partie 5**

1. Le critère compare des moyennes de scores.
   - Une sigmoïde bornerait et pourrait saturer les sorties.
2. Interpoler réel et faux, dériver C par rapport à l’entrée et moyenner (norme − 1)².
   - Des points non testés peuvent encore violer la borne.

[Retour à la question](practice-statement.md#q16)

### Q17

**TP 02 · Partie 6**

1. Des oscillations augmentent le Laplacien, tandis qu’un classifieur confiant et des classes équilibrées favorisent le mini-IS.
2. Comparer les moyennes et covariances des caractéristiques réelles et synthétiques avec le même extracteur.
   - Ajouter une inspection des copies et de la diversité par classe.

[Retour à la question](practice-statement.md#q17)

### Q18

**TP 03 · Questions 1.1 et 1.2**

1. Prendre les racines carrées pour retrouver les coefficients du signal.
   - Le seuil de reconnaissance dépend du chiffre et du tirage.
2. Les derniers pas directs rapprochent la distribution du bruit normal.
   - Au retour, le signal se renforce et les derniers pas ajustent les détails.

[Retour à la question](practice-statement.md#q18)

### Q19

**TP 03 · Diffusion latente**

1. Diviser 786 432 par 16 384.
   - Les 64 fois moins de sites spatiaux réduisent le travail répété du réseau pendant l’apprentissage et l’échantillonnage.
2. Pour MNIST, c est le chiffre et 10 le label vide.
   - En diffusion textuelle, utiliser les représentations de la consigne et de la chaîne vide.

[Retour à la question](practice-statement.md#q19)

### Q20

**TP 03 · Questions 2.2 à 2.5**

1. Le premier champ produit les arrivées associées à chaque bruit.
   - Le deuxième apprend sur ces couples et réduit les écarts de vitesse, ce qui aide les grands pas.
2. Générer les paires puis réentraîner coûte du calcul.
   - Un professeur imparfait transmet ses erreurs, donc comparer aussi les images, le juge et les écarts à la corde.

[Retour à la question](practice-statement.md#q20)

### Q21

**TP 03 · Synthèse**

1. Remplacer x₁ par x₀ + v puis isoler x₀ et additionner v pour obtenir x₁.
2. Si le bruit prédit est ε, l’estimation de x₁ vaut (x_t − (1 − t)ε)/t.
   - À t = 0,01 l’erreur est multipliée en amplitude par 99.

[Retour à la question](practice-statement.md#q21)

### Q22

**TP 03 · Devoir 3.1 à 3.4**

1. La dispersion dépasse le gain.
   - Examiner les différences appariées et répéter les graines avant une conclusion robuste.
2. La distance moyenne ne vaut qu’un cinquième de la référence.
   - Inspecter les voisins, les quasi-copies et la diversité, puis répéter avec plus de données réelles.

[Retour à la question](practice-statement.md#q22)

### Q23

**TP 04 · Partie 0**

1. Un signal aussi faible corrige peu les décisions anciennes.
   - Les portes du LSTM atténuent le problème, l’attention crée une connexion directe.
2. Le GPU calcule simultanément de nombreux scores durant l’apprentissage.
   - Une séquence très longue réintroduit une limite quadratique de mémoire et de calcul.

[Retour à la question](practice-statement.md#q23)

### Q24

**TP 04 · Partie 1**

1. Les requêtes et clés distinctes permettent des scores directionnels.
   - Les valeurs portent ce qui est transmis.
2. La division ramène la variance des scores vers 1 sous les hypothèses usuelles.
   - Les positions différencient des ordres que les seuls contenus ne décrivent pas.

[Retour à la question](practice-statement.md#q24)

### Q25

**TP 04 · Partie 2**

1. Les quatre projections carrées donnent 4 × 128².
   - Les deux projections du FFN donnent 8 × 128².
2. Les parts sont environ un tiers et deux tiers.
   - Sans résidus, la rétropropagation traverse toutes les transformations successives et peut devenir instable.

[Retour à la question](practice-statement.md#q25)

### Q26

**TP 04 · Parties 2 et 3**

1. Le bigramme ne voit qu’un caractère, le mini-GPT peut exploiter 128 caractères et reproduire des motifs plus longs sans vérifier le sens.
2. L’écart croissant suggère un surapprentissage.
   - Sélectionner le meilleur point de validation et tester hors domaine, sans assimiler cohérence et vérité.

[Retour à la question](practice-statement.md#q26)

### Q27

**TP 04 · Partie 4**

1. La grille de patchs mesure 32 × 32, contre 262 144 tokens pour un token par pixel d’origine.
   - Le nombre de paires est divisé par 256².
2. Le modèle prédit le bruit sur tous les patchs disponibles à un même instant.
   - GPT doit au contraire éviter de lire le prochain token cible.

[Retour à la question](practice-statement.md#q27)

### Q28

**TP 05 · Partie 0**

1. Maintenir constants modèle, paramètres et tickets.
   - Vérifier séparément JSON valide et prédiction conjointe de la catégorie et de l’urgence.
2. La règle explicite lève l’ambiguïté.
   - Si les erreurs persistent sur des tickets variés, envisager le SFT avec des exemples représentatifs.

[Retour à la question](practice-statement.md#q28)

### Q29

**TP 05 · Partie 1**

1. Mesurer recall@k par question.
   - Un code rare discrimine lexicalement, alors que des synonymes sans recouvrement peuvent être proches dans l’espace dense.
2. La requête joue le rôle de Q, les embeddings indexés de K et les textes de V.
   - Le RAG sélectionne des extraits et peut perdre une preuve au classement.

[Retour à la question](practice-statement.md#q29)

### Q30

**TP 05 · Partie 2**

1. Les 70 millions de paramètres ajustés demandent 1,12 Go.
   - Ajouter 14 Go pour la base 16 bits ou 3,5 Go pour 4 bits.
2. Le complet dépasse la carte et LoRA laisse seulement 0,88 Go avant activations.
   - QLoRA offre davantage de marge.
   - Un modèle de 0,5 milliard en complet occuperait 8 Go avant activations.

[Retour à la question](practice-statement.md#q30)

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
