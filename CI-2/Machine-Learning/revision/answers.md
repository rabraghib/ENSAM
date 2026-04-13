---
## PARTIE 1 - Introduction à l'Apprentissage Automatique
---

**Q1 (QCU) - Réponse : b)**

> **b) L'étude, la conception et le développement d'algorithmes permettant aux ordinateurs d'apprendre sans être explicitement programmés**
>
> _Justification :_ C'est la définition exacte donnée par Arthur Samuel dans le cours. Le Machine Learning permet aux ordinateurs d'apprendre à partir des données sans être explicitement programmés pour chaque tâche.

---

**Q2 (QCU) - Réponse : b)**

> **b) Données + Programme → Résultats**
>
> _Justification :_ En programmation classique, on dispose d'un programme (algorithme connu) et de données, et on obtient des résultats. Ex. : programme de gestion de stock.

---

**Q3 (QCU) - Réponse : c)**

> **c) Données + Résultats → Programme**
>
> _Justification :_ En Machine Learning, on dispose des données ET des résultats (exemples d'entrée/sortie), et l'algorithme trouve lui-même le programme/modèle.

---

**Q4 (QCM) - Réponses : a), c), d), e)**

> **a) Prédiction des prix immobiliers | c) Diagnostic médical automatisé | d) Recommandation de produits en ligne | e) Conduite autonome**
>
> _Justification :_ Ces 4 applications sont explicitement citées dans le cours. La création de feuilles Excel (b) et la rédaction manuelle de rapports (f) sont des tâches classiques, non liées au ML.

---

**Q5 (QCU) - Réponse : c)**

> **c) MIT (Massachusetts Institute of Technology)**
>
> _Justification :_ Le cours mentionne explicitement : "Le 21 avril 2020, Des chercheurs du MIT (Massachusetts Institute of Technology) ont créé un algorithme capable de trouver automatiquement de nouveaux antibiotiques."

---

**Q6 (QCM) - Réponses : a), c), d)**

> **a) Existence d'un modèle à apprendre | c) Modélisation mathématique impossible | d) Existence de données**
>
> _Justification :_ Les 3 conditions sont : (1) existence d'une corrélation entre variables, (2) pas de solution analytique possible, (3) existence de données représentatives. La disponibilité d'une formule analytique (b) est précisément ce qui rend le ML inutile. Un supercalculateur (e) n'est pas une condition.

---

**Q7 (QCU) - Réponse : c)**

> **c) L'intelligence artificielle**
>
> _Justification :_ Le cours précise : "Le Machine Learning ou Apprentissage automatique est une branche de l'intelligence artificielle."

---

**Q8 (QCU) - Réponse : c)**

> **c) L'historique d'achats et les recherches en ligne pour recommander des produits pertinents**
>
> _Justification :_ Le cours indique que le système de recommandation se base sur "les historiques d'achats, les recherches faites en ligne (Tracking Web) par un internaute pour lui recommander des produits qui pourront l'intéresser."

---

**Q9 (QCU) - Réponse : b)**

> **b) archive.ics.uci.edu/ml**
>
> _Justification :_ Le cours cite deux sources : `https://archive.ics.uci.edu/ml/index.php` et `https://www.kaggle.com/datasets`. La réponse la plus précisément citée est le UCI.

---

## PARTIE 2 - Types d'Apprentissage

---

**Q10 (QCU) - Réponse : b)**

> **b) Annotées avec leurs classes cibles**
>
> _Justification :_ "Des données (entrées) annotées de leurs sorties pour entraîner le modèle, c'est-à-dire que à chaque entrée est associée à une classe cible (sortie)."

---

**Q11 (QCU) - Réponse : b)**

> **b) Trouve seul les similarités dans les données et regroupe les items similaires**
>
> _Justification :_ "En apprentissage non supervisé, les données d'entrées ne sont pas annotées. L'algorithme s'applique à trouver les similarités et distinctions au sein de ces données, et à regrouper ensemble celles qui partagent des caractéristiques communes."

---

**Q12 (QCU) - Réponse : c)**

> **c) Un mélange de données étiquetées et non étiquetées**
>
> _Justification :_ "L'apprentissage semi-supervisé est une classe de techniques qui utilise un ensemble de données étiquetées et non étiquetées."

---

**Q13 (QCU) - Réponse : b)**

> **b) L'utilisation de données non étiquetées en combinaison avec des données étiquetées améliore significativement la qualité de l'apprentissage**
>
> _Justification :_ Citation directe du cours : "Il a été démontré que l'utilisation de données non étiquetées, en combinaison avec des données étiquetées, permet d'améliorer significativement la qualité de l'apprentissage."

---

**Q14 (QCU) - Réponse : c)**

> **c) Maximiser la somme des récompenses au cours du temps**
>
> _Justification :_ "L'agent cherche, au travers d'expériences itérées, un comportement décisionnel optimal, en ce sens qu'il maximise la somme des récompenses au cours du temps."

---

**Q15 (QCU) - Réponse : c)**

> **c) Stratégie ou politique**
>
> _Justification :_ Le cours définit la stratégie/politique comme "une fonction associant à l'état courant l'action à exécuter" que l'agent cherche à optimiser.

---

**Q16 (QCM) - Réponses : a), c), d)**

> **a) Chaque donnée d'entrée est associée à une classe cible | c) Une fois entraîné, le modèle peut prédire la cible sur de nouvelles données | d) Utilisé pour la classification et la régression**
>
> _Justification :_ L'apprentissage supervisé requiert des données annotées (a), permet la prédiction sur nouvelles données (c), et sert pour classification et régression (d). Les données ne sont pas non annotées (b), et l'algorithme ne crée pas ses propres catégories (e) - c'est le non supervisé.

---

**Q17 (QCU) - Réponse : b)**

> **b) Des tâches comme la conduite autonome, où un agent apprend des comportements complexes**
>
> _Justification :_ "En apprenant le comportement de conduite des humains, les algorithmes de Deep Learning avec l'apprentissage par renforcement permettent d'apprendre des tâches complexes comme la conduite."

---

## PARTIE 3 - Les 7 Étapes

---

**Q18 (QCU) - Réponse : c)**

> **c) L'acquisition de données**
>
> _Justification :_ L'étape 1 est "L'acquisition de données : l'algorithme se nourrissant des données en entrée, c'est une étape importante."

---

**Q19 (QCU) - Réponse : b)**

> **b) Supprimer les attributs inutiles, traiter les données manquantes et transformer les données**
>
> _Justification :_ Le cours précise que "certains attributs sont inutiles, d'autres doivent être modifiés afin d'être compris par l'algorithme, et certains éléments sont inutilisables car leurs données sont incomplètes."

---

**Q20 (QCU) - Réponse : d)**

> **d) 7**
>
> _Justification :_ Le titre du chapitre est "Les 7 étapes de l'apprentissage automatique".

---

**Q21 (QCU) - Réponse : b)**

> **b) Le tester sur un deuxième ensemble de données pour vérifier l'absence de sur-apprentissage**
>
> _Justification :_ "une fois l'algorithme entraîné sur un premier jeu de données, on l'évalue sur un deuxième ensemble de données afin de vérifier que le modèle ne fasse pas de surapprentissage."

---

**Q22 (QCU) - Réponse : c)**

> **c) D'ajuster les hyperparamètres pour de meilleures performances**
>
> _Justification :_ L'étape 6 est définie comme "Réglage des paramètres : Ajuster les paramètres pour de meilleures performances."

---

## PARTIE 4 - Classification

---

**Q23 (QCU) - Réponse : b)**

> **b) Une classification avec exactement deux étiquettes possibles, Y ∈ {0, 1}**
>
> _Justification :_ "Quand on a deux choix d'étiquettes possibles, on parle de Binary Classification. L'étiquette Y aura deux valeurs possibles 0 ou 1."

---

**Q24 (QCM) - Réponses : a), c), e)**

> **a) Tumeur maligne ou bénigne | c) Transaction frauduleuse ou non | e) SMS spam ou ham**
>
> _Justification :_ Ces trois exemples sont explicitement donnés dans le cours comme exemples de classification binaire. Classifier des chiffres (b) est multiclasses (10 classes). Prédire un prix (d) est une tâche de régression.

---

**Q25 (QCU) - Réponse : c)**

> **c) Du noir**
>
> _Justification :_ "Valeur du pixel proche de 0 : noir | Valeur du pixel proche de 1 (255) : blanc"

---

**Q26 (QCU) - Réponse : b)**

> **b) 8 bits**
>
> _Justification :_ "Prenons des images en niveau de gris : chaque pixel est codé sur 8 bits. Pixel est représenté par un nombre compris entre 0 et 255."

---

**Q27 (QCU) - Réponse : b)**

> **b) La reconnaissance échoue à cause du bruit trop fort**
>
> _Justification :_ Le cours précise "Avec un Nombre_de_pixels_errones=500 on obtient une reconnaissance non réussie à cause du bruit très fort." Vs 100 pixels erronés → reconnaissance réussie.

---

**Q28 (QCU) - Réponse : a)**

> **a) Une ligne séparant les deux groupes dans la classification**
>
> _Justification :_ "Le but du jeu c'est qu'on trouve une ligne (Boundary Decision) séparant les deux groupes (les cercles et les carrés)."

---

## PARTIE 5 - Régression Linéaire

---

**Q29 (QCU) - Réponse : b)**

> **b) H(x) = intercept + slope × x**
>
> _Justification :_ Citation directe du cours : "La fonction de prédiction pour une régression linéaire univariée est : H(x) = intercept + slope × x"

---

**Q30 (QCU) - Réponse : c)**

> **c) Le point d'intersection avec l'axe des ordonnées**
>
> _Justification :_ "intercept représente le point d'intersection avec l'axe des ordonnées" (et slope est la pente).

---

**Q31 (QCU) - Réponse : c)**

> **c) Corrélation forte positive**
>
> _Justification :_ Une valeur de r ≈ 0.872 est proche de 1, ce qui indique une corrélation forte et positive entre les deux variables.

---

**Q32 (QCU) - Réponse : c)**

> **c) `stats.linregress(X, Y)`**
>
> _Justification :_ Le code du cours utilise `from scipy import stats` puis `SL = stats.linregress(X, Y)`.

---

**Q33 (QCU) - Réponse : c)**

> **c) 23.09**
>
> _Justification :_ Le cours montre : "predict(22.5) → 23.093309207513975" et "f(np.array([22.5,1]), theta_final) donne: array([23.09330913])"

---

## PARTIE 6 - Descente de Gradient

---

**Q34 (QCU) - Réponse : b)**

> **b) Minimiser la fonction de coût J(θ)**
>
> _Justification :_ "Objectif : trouver θ qui minimise J(θ)"

---

**Q35 (QCU) - Réponse : c)**

> **c) α (alpha)**
>
> _Justification :_ Le cours nomme α le "taux d'apprentissage : learning_rate".

---

**Q36 (QCU) - Réponse : b)**

> **b) θ = θ - α × ∇J(θ)**
>
> _Justification :_ Dans le code du cours : `theta = theta - learning_rate * gradient(X, y, theta)`. La mise à jour se fait en soustrayant le gradient pondéré par le learning rate.

---

**Q37 (QCU) - Réponse : b)**

> **b) J(θ) = (1/2m) × Σ(f(X,θ) - y)²**
>
> _Justification :_ La fonction `erreur_somme_des_distances` dans le code est `(1/(2*m)) * np.sum((f(X, theta)-y)**2)`.

---

**Q38 (QCU) - Réponse : c)**

> **c) La taille de l'ensemble d'apprentissage**
>
> _Justification :_ Dans toutes les formules du cours, "m : est la taille de l'ensemble d'apprentissage."

---

**Q39 (QCU) - Réponse : c)**

> **c) 4**
>
> _Justification :_ "il faut implémenter les 4 fonctions clefs suivantes" : f (prédiction), erreur (coût), gradient, gradient_descent.

---

**Q40 (QCU) - Réponse : b)**

> **b) L'algorithme diverge**
>
> _Justification :_ Si le learning rate est trop grand, les mises à jour de θ sont trop importantes et la descente de gradient dépasse le minimum, causant une divergence.

---

**Q41 (QCU) - Réponse : c)**

> **c) L'erreur (la valeur de la fonction de coût) pour observer la convergence**
>
> _Justification :_ Le code contient `historique_des_erreurs[i] = erreur_somme_des_distances(X, y, theta)` - on stocke les erreurs à chaque itération puis on les trace.

---

## PARTIE 7 - Régression Polynomiale

---

**Q42 (QCU) - Réponse : b)**

> **b) La relation entre X et Y est non linéaire et ne peut pas être modélisée par une droite**
>
> _Justification :_ "La régression polynomiale permet de modéliser des relations complexes qui ne sont pas forcément linéaires."

---

**Q43 (QCU) - Réponse : b)**

> **b) Y = aₙ·xⁿ + aₙ₋₁·xⁿ⁻¹ + … + a₁·x¹ + a₀·x⁰**
>
> _Justification :_ Citation directe du cours : "Y = an·xn + an–1·xn-1 + … + a1·x1 + a0·x0"

---

**Q44 (QCU) - Réponse : c)**

> **c) Un risque élevé de sur-apprentissage (overfitting)**
>
> _Justification :_ Le cours montre que le polynôme de degré 10 colle parfaitement aux données d'entraînement mais généralisera mal - c'est la définition du sur-apprentissage.

---

**Q45 (QCU) - Réponse : a)**

> **a) Colle parfaitement aux données d'entraînement mais généralise mal**
>
> _Justification :_ Le sur-apprentissage (overfitting) signifie que le modèle est trop complexe, mémorise le bruit du dataset d'entraînement, et échoue sur de nouvelles données.

---

## PARTIE 8 - Régression Logistique et Sigmoïde

---

**Q46 (QCU) - Réponse : b)**

> **b) 0 et 1**
>
> _Justification :_ "la fonction sigmoid (Sigmoid Function) produit des valeurs comprises entre 0 et 1."

---

**Q47 (QCU) - Réponse : c)**

> **c) σ(x) = 1 / (1 + e⁻ˣ)**
>
> _Justification :_ La formule du cours est : `sigmoide(x) = 1 / (1 + e⁻ˣ)` (avec e exposant négatif x).

---

**Q48 (QCM) - Réponses : a), b), d), e)**

> **a) Trouver la probabilité d'un événement | b) Résoudre des problèmes de classification | d) Déterminer si un SMS est spam ou non | e) Diagnostiquer si une tumeur est maligne ou bénigne**
>
> _Justification :_ Ces quatre points sont explicitement donnés dans le cours. La régression logistique n'est pas réservée à la régression de valeurs continues (c).

---

**Q49 (QCU) - Réponse : b)**

> **b) Biais (bias)**
>
> _Justification :_ "θ₀ est une constante nommée le bias (biais)"

---

**Q50 (QCU) - Réponse : b)**

> **b) Si S(X) > 0 → classe 1, si S(X) < 0 → classe 0**
>
> _Justification :_ Le cours précise : "S(X(i)) > 0 : quand la classe (étiquette) vaut 1 | S(X(i)) < 0 : quand la classe (étiquette) vaut 0"

---

**Q51 (QCU) - Réponse : b)**

> **b) La Log-Loss (entropie croisée)**
>
> _Justification :_ La fonction de coût de la régression logistique est : `J(θ) = -(1/m) × Σ [y·log(h(x)) + (1-y)·log(1-h(x))]` - c'est la log-loss.

---

**Q52 (QCU) - Réponse : b)**

> **b) Non, elle ne nécessite pas de relation linéaire**
>
> _Justification :_ "Ne nécessite pas de relation linéaire entre les variables dépendantes et indépendantes."

---

**Q53 (QCU) - Réponse : c)**

> **c) 0.9839**
>
> _Justification :_ Le cours indique : "score sur data test : 0.9838516746411483"

---

**Q54 (QCU) - Réponse : b)**

> **b) La probabilité que X appartienne à la classe "1" après passage dans la sigmoïde**
>
> _Justification :_ "Le résultat obtenu par la fonction sigmoid(θ·X) est interprété comme la probabilité que l'observation X soit d'un label (étiquette) 1."

---

## PARTIE 9 - Représentation des Données Textuelles

---

**Q55 (QCU) - Réponse : b)**

> **b) Représentation des données textuelles par le compte d'occurrences des termes**
>
> _Justification :_ Le Bag of Words est une représentation sparse des données textuelles qui compte les occurrences de chaque terme dans chaque document.

---

**Q56 (QCU) - Réponse : b)**

> **b) Une matrice sparse binaire (1 si le terme est présent, 0 sinon)**
>
> _Justification :_ Le cours précise : "Matrice sparse binaire : CountVectorizer(binary=True)" - avec binary=True, la valeur est 1 si le terme apparaît au moins une fois, 0 sinon.

---

**Q57 (QCU) - Réponse : a)**

> **a) Term Frequency - Inverse Document Frequency**
>
> _Justification :_ TF-IDF = "term frequency-inverse document frequency" - cité directement dans le cours.

---

**Q58 (QCU) - Réponse : b)**

> **b) L'importance du terme dans le document courant (fréquence locale)**
>
> _Justification :_ "La fréquence de terme, TF, dans un document donné montre l'importance de ce terme dans le document en question."

---

**Q59 (QCU) - Réponse : b)**

> **b) L'importance générale du terme dans l'ensemble des documents du corpus**
>
> _Justification :_ "La fréquence inverse de document, IDF, est une mesure de l'importance générale du terme dans l'ensemble des documents."

---

**Q60 (QCU) - Réponse : b)**

> **b) Faible (il sera pénalisé)**
>
> _Justification :_ L'IDF pénalise les termes très fréquents dans tout le corpus (comme "le", "la", "et") car ils n'apportent pas d'information discriminante. Leur IDF sera faible → TF-IDF faible.

---

**Q61 (QCU) - Réponse : c)**

> **c) `TfidfVectorizer`**
>
> _Justification :_ Le cours montre l'utilisation de `TfidfVectorizer` de sklearn pour calculer le TF-IDF.

---

**Q62 (QCM) - Réponses : a), c)**

> **a) Bags-of-words | c) TF-IDF**
>
> _Justification :_ "Il existe principalement deux méthodes qui permettent de transformer et d'extraire de l'information grâce à la tokenization. On parle de représentation sparse des données qui sont réalisés grâce à deux méthodes : bags-of-words & TF-IDF."

---

## PARTIE 10 - Les Arbres de Décision

---

**Q63 (QCU) - Réponse : b)**

> **b) Les classes finales prédites**
>
> _Justification :_ Dans un arbre de décision, les feuilles sont les nœuds terminaux qui contiennent la classe finale attribuée aux exemples qui y arrivent.

---

**Q64 (QCM) - Réponses : a), b), c), e), f)**

> **a) Simples à comprendre et visualiser | b) Coût logarithmique | c) Données catégorielles et numériques | e) Multi-classes | f) Modèle boîte blanche**
>
> _Justification :_ Ces 5 avantages sont explicitement listés dans le cours. "Toujours les plus performants" (d) est faux - ils peuvent avoir du sur-apprentissage.

---

**Q65 (QCU) - Réponse : c)**

> **c) E(S) = -Σ [portion(c) × log₂(portion(c))]**
>
> _Justification :_ La formule du cours est : `Entropie(S) = -1 × Σ [portion(c) × log₂(portion(c))]`

---

**Q66 (QCU) - Réponse : c)**

> **c) 0**
>
> _Justification :_ "Un échantillon complètement homogène a une entropie de 0." Si toutes les instances appartiennent à une même classe, portion(c) = 1 pour cette classe → log₂(1) = 0 → E = 0.

---

**Q67 (QCU) - Réponse : c)**

> **c) 1.0**
>
> _Justification :_ Le cours calcule explicitement : `E(S) = -(0.5 × log₂(0.5) + 0.5 × log₂(0.5)) = 1.0`

---

**Q68 (QCU) - Réponse : b)**

> **b) Gain(S, A) = Entropie(S) - Σ pᵢ × Entropie(Sᵢ)**
>
> _Justification :_ La formule du cours est : `Gain(S, Attribut) = Entropie(S) - Σ [pᵢ × Entropie(Sᵢ)]`

---

**Q69 (QCU) - Réponse : b)**

> **b) Le plus grand gain d'information**
>
> _Justification :_ "Il faut sélectionner l'attribut avec le plus grand gain d'information."

---

**Q70 (QCU) - Réponse : b)**

> **b) L'attribut A car son gain est le plus grand**
>
> _Justification :_ "Gain(S,B) = 0 < Gain(S,A) = 1 donc on doit faire le partitionnement selon A qui donne le plus grand gain."

---

**Q71 (QCU) - Réponse : b)**

> **b) GINI(S) = 1 - Σ [portion(c)]²**
>
> _Justification :_ La formule du cours est : `GINI(S) = 1 - Σ [portion(c)]²`

---

**Q72 (QCU) - Réponse : c)**

> **c) 0.5**
>
> _Justification :_ Le cours calcule : `GINI(S) = 1 - ((0.5)² + (0.5)²) = 1 - (0.25 + 0.25) = 0.5`

---

**Q73 (QCU) - Réponse : b)**

> **b) La plus petite mesure de désordre**
>
> _Justification :_ "On prend l'attribut qui donne la plus petite mesure de désordre." et "Mesure_de_desordre(S,B) > Mesure_de_desordre(S,A) donc on doit faire le partitionnement selon A qui donne la plus petite mesure de désordre."

---

**Q74 (QCU) - Réponse : a)**

> **a) Mesure_Désordre(S, A) = Σ pᵢ × GINI(Sᵢ)**
>
> _Justification :_ La formule du cours est : `Mesure_de_Désordre(S, Attribut) = Σ [pᵢ × GINI(Sᵢ)]`

---

**Q75 (QCU) - Réponse : b)**

> **b) De haut en bas, sans retour en arrière**
>
> _Justification :_ "Construit l'arbre de haut en bas, sans retour en arrière."

---

**Q76 (QCU) - Réponse : b)**

> **b) Une feuille de l'arbre avec la classe attribuée**
>
> _Justification :_ "Si tous les exemples d'un nœud fils sont homogènes, affecter leur classe au nœud → Une feuille de l'arbre"

---

**Q77 (QCU) - Réponse : b)**

> **b) Fixer une profondeur maximale (`max_depth`) et un nombre minimal d'exemples par feuille (`min_samples_leaf`)**
>
> _Justification :_ "Choisir des bonnes valeurs pour les paramètres profondeur maximale (max_depth) et nombre minimal d'exemples par feuille (min_samples_leaf) permet d'éviter ce problème."

---

**Q78 (QCU) - Réponse : b)**

> **b) `DecisionTreeRegressor`**
>
> _Justification :_ "Pour la régression avec les arbres de décision, scikit-learn offre la classe DecisionTreeRegressor."

---

**Q79 (QCU) - Réponse : b)**

> **b) Iterative Dichotomiser 3**
>
> _Justification :_ Le cours précise : "ID3 : Iterative Dichotomiser 3"

---

**Q80 (QCM) - Réponses : a), b), c), e), f)**

> **a) ID3 | b) CART | c) C4.5 | e) OC1 | f) SPRINT**
>
> _Justification :_ Les algorithmes listés dans le cours sont : ID3, CART, C4.5, OC1, SLIQ, SPRINT. "Random Forest" (d) est un algorithme d'ensemble non mentionné dans cette liste.

---

**Q81 (QCU) - Réponse : b)**

> **b) La portion du sous-ensemble Sᵢ par rapport à l'ensemble S**
>
> _Justification :_ "pᵢ est la portion du sous ensemble d'instances Sᵢ par rapport à l'ensemble d'instances S : pᵢ = Nombre de lignes de Sᵢ / Nombre de lignes de S"

---

**Q82 (QCU) - Réponse : b)**

> **b) Des seuils de partition et on choisit celui qui donne le meilleur gain/GINI**
>
> _Justification :_ Pour les attributs continus, on teste différents seuils de partition (ex. `X0 ≤ 1.5`, `X2 ≤ 6.5`) et on choisit le seuil qui maximise le gain d'information ou minimise l'indice de GINI.

---

## PARTIE 11 - Matrice de Confusion

---

**Q83 (QCU) - Réponse : b)**

> **b) Sont positifs et classés positifs**
>
> _Justification :_ VP = Vrais Positifs = échantillons positifs qui sont correctement classés comme positifs.

---

**Q84 (QCU) - Réponse : b)**

> **b) Sont négatifs mais classés positifs**
>
> _Justification :_ FP = Faux Positifs = "le quatrième groupe contient les Fn échantillons – qui sont classés +" - en réalité, FP sont les négatifs classés positifs.

---

**Q85 (QCU) - Réponse : a)**

> **a) Sont positifs mais classés négatifs**
>
> _Justification :_ FN = Faux Négatifs = "le deuxième contient les Fp échantillons + qui sont classés –" - les positifs incorrectement classés négatifs.

---

**Q86 (QCU) - Réponse : b)**

> **b) La trace de la matrice (somme de la diagonale)**
>
> _Justification :_ "Le nombre d'exemples qui sont bien classés est égal à la trace de la matrice de confusion : trace(MC) = somme de la diagonale (MC)"

---

**Q87 (QCU) - Réponse : c)**

> **c) 95**
>
> _Justification :_ Dans la matrice de confusion du cours pour les SMS : Ham correctement classé Ham (VP) = 95.

---

**Q88 (QCU) - Réponse : a)**

> **a) 3**
>
> _Justification :_ Dans la matrice de confusion du cours : Spam classé Ham (FP) = 3.

---

## PARTIE 12 - KNN

---

**Q89 (QCU) - Réponse : c)**

> **c) La classification ET la régression**
>
> _Justification :_ "C'est un algorithme qui peut servir autant pour la classification que la régression."

---

**Q90 (QCU) - Réponse : b)**

> **b) Regarde les k données les plus proches et vote pour la classe majoritaire**
>
> _Justification :_ "le principe de ce modèle consiste en effet à choisir les k données les plus proches du point étudié afin d'en prédire sa valeur (sa classe)."

---

**Q91 (QCU) - Réponse : b)**

> **b) Rouge**
>
> _Justification :_ "si on utilise le 5-NN, on peut prédire que la nouvelle donnée appartient à la classe rouge puisqu'elle a 3 rouges et 2 bleus dans son entourage. Vote Majoritaire."

---

**Q92 (QCU) - Réponse : b)**

> **b) Pour simplifier le vote majoritaire et éviter les égalités**
>
> _Justification :_ "K doit être un nombre impair pour simplifier le vote majoritaire."

---

**Q93 (QCU) - Réponse : b)**

> **b) La moyenne des k valeurs cibles des voisins**
>
> _Justification :_ "Si régression, retourner la moyenne des k étiquettes" (étape 7 de l'algorithme KNN).

---

**Q94 (QCU) - Réponse : b)**

> **b) La prédiction est lente et coûteuse en mémoire car il faut stocker tous les exemples et recalculer les distances**
>
> _Justification :_ "Prédiction Lente et coûteuse en temps et en mémoire, car il faut stocker tous les exemples et il faut les revoir de nouveau pour chaque prédiction."

---

**Q95 (QCU) - Réponse : b)**

> **b) La phase d'entraînement est rapide (pas de modèle à construire)**
>
> _Justification :_ Dans les avantages : "Apprentissage rapide" et "Ne nécessite pas une généralisation de modèle" - il n'y a pas de phase d'entraînement à proprement parler.

---

**Q96 (QCU) - Réponse : b)**

> **b) Hyperparamètre (variable de contrôle)**
>
> _Justification :_ "K est un hyperparamètre ou une variable de contrôle pour le modèle de prédiction."

---

**Q97 (QCU) - Réponse : c)**

> **c) Si régression, retourner la moyenne des k étiquettes**
>
> _Justification :_ L'algorithme KNN liste 8 étapes. L'étape 7 est : "Si régression, retourner la moyenne des k étiquettes" (étape 8 = classification).

---

**Q98 (QCM) - Réponses : a), b), c), e)**

> **a) Méthode supervisée | b) Pas de généralisation de modèle | c) Incompatible avec SelectFromModel | e) Utile pour données non linéaires**
>
> _Justification :_ KNN est supervisé (a), ne construit pas de modèle (b), est incompatible avec SelectFromModel car pas de .coef\_ (c), et fonctionne pour les données non linéaires (e). KNN est mauvais pour les grandes dimensions (d est faux).

---

## PARTIE 13 - Feature Selection

---

**Q99 (QCU) - Réponse : b)**

> **b) Un processus pour trouver un sous-ensemble de variables pertinentes afin de minimiser la perte d'information**
>
> _Justification :_ "Il consiste, étant donné des données dans un espace de grande dimension, à trouver un sous-ensemble de variables pertinentes. C'est-à-dire que l'on cherche à minimiser la perte d'information venant de la suppression de toutes les autres variables."

---

**Q100 (QCU) - Réponse : b)**

> **b) Réduction de la dimensionnalité**
>
> _Justification :_ "C'est une méthode de réduction de la dimensionnalité."

---

**Q101 (QCM) - Réponses : a), c), d)**

> **a) Réduit le sur-ajustement | c) Améliore la précision | d) Réduit le temps de formation**
>
> _Justification :_ Les 3 avantages explicitement cités : "Réduit le sur-ajustement", "Améliore la précision", "Réduit le temps de formation". L'option b (augmente le temps) est le contraire, et e (ajoute du bruit) est faux.

---

**Q102 (QCU) - Réponse : b)**

> **b) Incompatible avec KNN car KNN ne développe pas de fonction paramétrée**
>
> _Justification :_ "SelectFromModel est incompatible avec l'estimateur KNN puisque il ne développe pas une fonction paramétrée."

---

**Q103 (QCU) - Réponse : c)**

> **c) En premier, avant la modélisation**
>
> _Justification :_ "La sélection des fonctionnalités et le nettoyage des données doivent être la première et la plus importante étape de la conception de votre modèle."

---

**Q104 (QCU) - Réponse : c)**

> **c) `.coef_`**
>
> _Justification :_ "SelectFromModel est compatible avec les estimateurs qui développent une fonction paramétrée (le vecteur theta pour la regression logistique par exemple) qui possèdent l'attribut .coef\_"

---

## PARTIE 14 - SVM

---

**Q105 (QCU) - Réponse : b)**

> **b) Support Vector Machine**
>
> _Justification :_ SVM = Support Vector Machine - définition du cours.

---

**Q106 (QCU) - Réponse : b)**

> **b) Séparateur à vaste marge**
>
> _Justification :_ "Support Vector Machine (SVM) est un modèle linéaire pour les problèmes de classification et de régression. Les SVM sont appelées les séparateurs à vaste marge."

---

**Q107 (QCU) - Réponse : b)**

> **b) Trouver l'hyperplan qui maximise la marge entre les classes**
>
> _Justification :_ "L'objectif est de maximiser la marge. L'hyperplan pour lequel la marge est maximale est l'hyperplan optimal."

---

**Q108 (QCU) - Réponse : b)**

> **b) Les points les plus proches de la frontière de séparation de chaque classe**
>
> _Justification :_ "nous trouvons les points les plus proches de la ligne à partir des deux classes. Ces points sont appelés vecteurs de support."

---

**Q109 (QCU) - Réponse : b)**

> **b) La distance entre la frontière de séparation et les vecteurs de support**
>
> _Justification :_ "nous calculons la distance entre la ligne et les vecteurs de support. Cette distance s'appelle la marge."

---

**Q110 (QCU) - Réponse : b)**

> **b) La classe positive (+)**
>
> _Justification :_ Le cours précise : "f(x) > 0, on classe « + »"

---

**Q111 (QCU) - Réponse : b)**

> **b) Minimiser la norme du vecteur de paramètres ||β||**
>
> _Justification :_ "Maximiser la marge revient à minimiser la norme du vecteur de paramètres β"

---

**Q112 (QCU) - Réponse : c)**

> **c) 2 / ||β||**
>
> _Justification :_ "La marge maximale est égale à 2/||β||"

---

**Q113 (QCU) - Réponse : b)**

> **b) Projeter les données dans un espace de dimension supérieure où elles deviennent séparables**
>
> _Justification :_ "Ces données peuvent être converties en données séparables linéairement dans une dimension supérieure."

---

**Q114 (QCU) - Réponse : b)**

> **b) Le carré de la distance du point à l'origine**
>
> _Justification :_ "La coordonnée z est le carré de la distance du point à l'origine."

---

**Q115 (QCU) - Réponse : c)**

> **c) f(x) = +1**
>
> _Justification :_ "f(x) = ±1 on est sur les droites délimitant des vecteurs de support" - spécifiquement +1 pour la droite des vecteurs de support positifs.

---

**Q116 (QCU) - Réponse : c)**

> **c) Des problèmes linéaires et non linéaires**
>
> _Justification :_ "Il peut résoudre des problèmes linéaires et non linéaires et fonctionne bien pour de nombreux problèmes pratiques."

---

## PARTIE 15 - Questions de Synthèse

---

**Q117 (QCU) - Réponse : c)**

> **c) KNN**
>
> _Justification :_ KNN utilise le vote majoritaire parmi les k voisins les plus proches pour classer une nouvelle observation.

---

**Q118 (QCU) - Réponse : c)**

> **c) Arbre de décision**
>
> _Justification :_ "Modèle en boîte blanche : le résultat est facile à conceptualiser et à visualiser." - cité comme avantage des arbres de décision.

---

**Q119 (QCM) - Réponses : a), b), c)**

> **a) Arbre de décision | b) KNN | c) SVM**
>
> _Justification :_ Les arbres de décision (classification et régression), KNN (classification et régression), et SVM (classification et régression) sont tous mentionnés dans le cours comme pouvant faire les deux. La régression logistique (d) est principalement pour la classification, la régression linéaire (e) pour la régression uniquement.

---

**Q120 (QCU) - Réponse : b)**

> **b) KNN est plus lent en prédiction car il doit recalculer les distances pour chaque nouvelle entrée**
>
> _Justification :_ "Ils sont rapides et efficaces par rapport à KNN" (pour les arbres) et KNN est "Prédiction Lente et coûteuse en temps et en mémoire."

---

**Q121 (QCU) - Réponse : c)**

> **c) SVM**
>
> _Justification :_ L'objectif de SVM est de "maximiser la marge. L'hyperplan pour lequel la marge est maximale est l'hyperplan optimal."

---

**Q122 (QCU) - Réponse : c)**

> **c) Les deux donnent exactement le même résultat**
>
> _Justification :_ Le cours montre "score sur data train : 0.9976923076923077 | score sur data test : 0.9838516746411483" pour CountVectorizer avec ET sans binary=True - les résultats sont identiques dans les deux cas.

---

**Q123 (QCU) - Réponse : c)**

> **c) ID3**
>
> _Justification :_ "ID3 : Construit un arbre de décision de façon récursive en choisissant l'attribut qui maxime le gain d'information selon l'entropie de Shannon."

---

**Q124 (QCU) - Réponse : b)**

> **b) CART**
>
> _Justification :_ L'algorithme CART utilise l'indice de GINI comme critère de partitionnement. Dans le cours, le calcul de GINI est illustré avec des exemples CART.

---

**Q125 (QCM) - Réponses : a), c), d)**

> **a) L'apprentissage supervisé utilise des données étiquetées | c) L'apprentissage non supervisé regroupe automatiquement les données selon leurs similarités | d) L'apprentissage supervisé peut faire des prédictions sur de nouvelles données**
>
> _Justification :_ L'apprentissage supervisé = données étiquetées (a) + prédictions sur nouvelles données (d). Le non supervisé = pas de labels, clustering automatique (c). B et e sont faux (inversés).

---

**Q126 (QCU) - Réponse : b)**

> **b) `from sklearn.linear_model import LogisticRegression`**
>
> _Justification :_ Le cours montre : `from sklearn.linear_model import LogisticRegression` dans l'application de la régression logistique.

---

**Q127 (QCU) - Réponse : b)**

> **b) Accuracy = (VP + VN) / Total**
>
> _Justification :_ L'exactitude est le rapport entre le nombre d'exemples bien classés (VP + VN = trace de la matrice) et le nombre total d'exemples.

---

**Q128 (QCU) - Réponse : c)**

> **c) `.fit()`**
>
> _Justification :_ Dans tous les exemples scikit-learn du cours, la méthode `.fit(x, label)` (ou `.fit(X, y)`) est utilisée pour entraîner le modèle.

---

**Q129 (QCU) - Réponse : b)**

> **b) Sur-apprentissage (overfitting)**
>
> _Justification :_ "Sur-apprentissage : parfois les arbres générés sont trop complexes et généralisent mal."

---

**Q130 (QCU) - Réponse : b)**

> **b) En classification, les sorties (y) sont des étiquettes de classes discrètes ; en régression, ce sont des valeurs réelles continues**
>
> _Justification :_ Pour les arbres de régression : "les y ne sont pas des étiquettes de classes mais des valeurs réelles." La classification prédit des catégories, la régression prédit des valeurs numériques.

---

## Tableau Récapitulatif des Réponses

| Q   | Rép.    | Q   | Rép.    | Q   | Rép.      | Q   | Rép.      | Q   | Rép.  |
| --- | ------- | --- | ------- | --- | --------- | --- | --------- | --- | ----- |
| 1   | b       | 27  | b       | 53  | c         | 79  | b         | 105 | b     |
| 2   | b       | 28  | a       | 54  | b         | 80  | a,b,c,e,f | 106 | b     |
| 3   | c       | 29  | b       | 55  | b         | 81  | b         | 107 | b     |
| 4   | a,c,d,e | 30  | c       | 56  | b         | 82  | b         | 108 | b     |
| 5   | c       | 31  | c       | 57  | a         | 83  | b         | 109 | b     |
| 6   | a,c,d   | 32  | c       | 58  | b         | 84  | b         | 110 | b     |
| 7   | c       | 33  | c       | 59  | b         | 85  | a         | 111 | b     |
| 8   | c       | 34  | b       | 60  | b         | 86  | b         | 112 | c     |
| 9   | b       | 35  | c       | 61  | c         | 87  | c         | 113 | b     |
| 10  | b       | 36  | b       | 62  | a,c       | 88  | a         | 114 | b     |
| 11  | b       | 37  | b       | 63  | b         | 89  | c         | 115 | c     |
| 12  | c       | 38  | c       | 64  | a,b,c,e,f | 90  | b         | 116 | c     |
| 13  | b       | 39  | c       | 65  | c         | 91  | b         | 117 | c     |
| 14  | c       | 40  | b       | 66  | c         | 92  | b         | 118 | c     |
| 15  | c       | 41  | c       | 67  | c         | 93  | b         | 119 | a,b,c |
| 16  | a,c,d   | 42  | b       | 68  | b         | 94  | b         | 120 | b     |
| 17  | b       | 43  | b       | 69  | b         | 95  | b         | 121 | c     |
| 18  | c       | 44  | c       | 70  | b         | 96  | b         | 122 | c     |
| 19  | b       | 45  | a       | 71  | b         | 97  | c         | 123 | c     |
| 20  | d       | 46  | b       | 72  | c         | 98  | a,b,c,e   | 124 | b     |
| 21  | b       | 47  | c       | 73  | b         | 99  | b         | 125 | a,c,d |
| 22  | c       | 48  | a,b,d,e | 74  | a         | 100 | b         | 126 | b     |
| 23  | b       | 49  | b       | 75  | b         | 101 | a,c,d     | 127 | b     |
| 24  | a,c,e   | 50  | b       | 76  | b         | 102 | b         | 128 | c     |
| 25  | c       | 51  | b       | 77  | b         | 103 | c         | 129 | b     |
| 26  | b       | 52  | b       | 78  | b         | 104 | c         | 130 | b     |
