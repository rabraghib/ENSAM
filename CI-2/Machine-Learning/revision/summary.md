# 🧠 Aide-mémoire : Machine Learning

## 1. 🚀 Fondamentaux

**Principe :** Apprentissage de modèles cachés à partir de données, sans programmation explicite ($y = f(x)$).

- **Exemples :** MNIST (reconnaissance chiffres 28x28, testé avec injection de bruit), Credit Scoring.

|                   |                                  |                            |                             |
| ----------------- | -------------------------------- | -------------------------- | --------------------------- |
| **Type**          | **Caractéristique**              | **Tâches**                 | **Algorithmes**             |
| **Supervisé**     | Données annotées (cible connue)  | Classification, Régression | Arbres, SVM, K-NN, Reg. Log |
| **Non Supervisé** | Données brutes (sans étiquette)  | Clustering, Associations   | K-Means, Apriori            |
| **Renforcement**  | Apprentissage par essais/erreurs | Prise de décision          | Q-Learning                  |

**Pipeline (7 Étapes) :** 1) Acquisition $\rightarrow$ 2) Nettoyage $\rightarrow$ 3) Sélection des caractéristiques $\rightarrow$ 4) Choix modèle $\rightarrow$ 5) Apprentissage (`.fit`) $\rightarrow$ 6) Évaluation (`.predict`, `.score`) $\rightarrow$ 7) Déploiement.

## 2. 🧹 Préparation & Feature Selection

**Nettoyage (Ex: Credit Scoring) :** Remplacement des valeurs manquantes (NaN) par la moyenne.

```
import pandas as pd
df = pd.read_csv("data.csv")
df.fillna(value=df.mean(), inplace=True) # Crucial pour éviter les erreurs
df.drop(columns=["Col_Inutile"], inplace=True)
```

**Feature Selection (Réduction de dimension) :**

Améliore la précision, réduit le surapprentissage et accélère le calcul. Incompatible avec K-NN.

```
from sklearn.feature_selection import VarianceThreshold, SelectKBest, chi2, SelectFromModel
from sklearn.tree import DecisionTreeClassifier

# 1. Filtre par variance (supprime variables constantes/bruit)
X_var = VarianceThreshold(threshold=0.2).fit_transform(X)

# 2. Top K variables via test statistique (chi2)
X_kbest = SelectKBest(chi2, k=3).fit_transform(X, y)

# 3. Via l'importance d'un modèle (ex: Arbre)
selector = SelectFromModel(DecisionTreeClassifier(), threshold='mean')
X_model = selector.fit_transform(X, y)
index_gardes = [i for i, val in enumerate(selector.get_support()) if val]
```

## 3. 📈 Régressions : Linéaire & Logistique

### Régression Linéaire (Prédiction Continue)

- **Univariée (Droite) :** $H(x) = slope \times x + intercept$

- **Polynomiale (Courbe) :** $Y = a_n x^n + ... + a_0$ (gère la non-linéarité).

```
from scipy import stats
import numpy as np

# Linéaire
slope, intercept, r_value, p_value, std_err = stats.linregress(X, Y)
# Polynomiale (degré 3)
poly = np.poly1d(np.polyfit(X, Y, deg=3)) # Fit poly(...) de prediction
```

### Régression Logistique (Classification Discrète)

Prédiction de probabilités via **Sigmoïde** (valeurs entre 0 et 1).

- **Sigmoïde :** $sigmoide(x) = \frac{1}{1 + e^{-x}}$

- **Hypothèse :** $H(X) = \frac{1}{1 + \exp(-\theta \cdot X)}$

```
from sklearn.linear_model import LogisticRegression
clf = LogisticRegression(C=1.0).fit(X_train, y_train)
```

### Descente de Gradient (Implémentation Manuelle)

Optimisation itérative des poids $\theta$.

- **Mise à jour :** $\theta_j = \theta_j - \alpha \frac{\partial J(\theta)}{\partial \theta_j}$ ($\alpha$ = `learning_rate`).

- **Astuce Biais :** Insérer une colonne de 1 dans $X$ (`np.concatenate((np.array([1]), x))`).

## 4. 🌳 Arbres de Décision

**Principe :** Nœuds = questions, Branches = choix, Feuilles = décisions.

- **Avantage :** Très rapide (logarithmique), transparent (Credit Scoring).

- **Risque :** Surapprentissage (`max_depth`, `min_samples_leaf` pour limiter).

- **Critères (Maximiser l'homogénéité) :**
  - **Entropie (ID3) :** $E(S) = - \sum p_c \log_2(p_c)$. On **maximise le Gain d'Information** : $Gain = E(S) - \sum \frac{|S_i|}{|S|} E(S_i)$.

  - **Gini (CART) :** $G(S) = 1 - \sum (p_c)^2$. On **minimise le Désordre** : $D = \sum \frac{|S_i|}{|S|} G(S_i)$.

```
from sklearn.tree import DecisionTreeClassifier, export_graphviz
import pydotplus

clf = DecisionTreeClassifier(criterion="gini", max_depth=3).fit(X_train, y_train)
graph = pydotplus.graph_from_dot_data(export_graphviz(clf, out_file=None))
graph.write_svg('arbre.svg')
```

## 5. 📍 K-Nearest Neighbors (K-NN)

**Principe :** Vote majoritaire parmi les $K$ voisins les plus proches (Régression = moyenne). $K$ doit être impair.

- **Distances :** Euclidienne ($\sqrt{\sum (x_i - y_i)^2}$) ou Manhattan.

```
from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=5, metric="euclidean").fit(X_train, y_train)

# --- Implémentation 100% Numpy ---
import numpy as np
L = np.argsort(distances)      # 1. Trier les indices des distances
voisins = Y_train[L[:k]]       # 2. Prendre les K premiers labels
classe = np.argmax(np.bincount(voisins)) # 3. Classe majoritaire
```

## 6. 🛡️ Support Vector Machine (SVM)

**Principe :** Séparateur à vaste marge. Trouve l'hyperplan maximisant la distance (marge) avec les Vecteurs de Support.

- **Paramètre C :** Petit $C$ = marge souple (tolère erreurs), Grand $C$ = marge stricte.

- **Kernel Trick :** Projette en dimension supérieure si non-linéaire (Noyaux : `linear`, `poly`, `rbf`).

- **Multi-classes :** _One vs All_ (1 vs Reste) ou _One vs One_ (Paires successives $\rightarrow$ Vote majoritaire).

```
from sklearn.svm import SVC
svm = SVC(kernel='rbf', C=1.0).fit(X_train, y_train)
```

## 7. 📊 Métriques d'Évaluation des Modèles

### A. Pour la Classification (Matrice de Confusion)

Croise les prédictions avec la réalité.

|                      |                        |                        |
| -------------------- | ---------------------- | ---------------------- |
|                      | **Prédit Positif (+)** | **Prédit Négatif (-)** |
| **Réel Positif (+)** | Vrais Positifs ($VP$)  | Faux Négatifs ($FN$)   |
| **Réel Négatif (-)** | Faux Positifs ($FP$)   | Vrais Négatifs ($VN$)  |

- **Accuracy (Exactitude) :** $\frac{VP + VN}{VP + VN + FP + FN}$ $\rightarrow$ _Taux de prédictions correctes globales._

- **Precision (Précision) :** $\frac{VP}{VP + FP}$ $\rightarrow$ _Parmi tout ce que j'ai prédit positif, combien le sont vraiment ? (Utile si les Faux Positifs coûtent cher, ex: Spam)._

- **Recall / Sensibilité (Rappel) :** $\frac{VP}{VP + FN}$ $\rightarrow$ _Parmi les vrais positifs existants, combien ai-je réussi à détecter ? (Utile si rater un Positif est grave, ex: Cancer)._

- **F1-Score :** $2 \times \frac{Precision \times Recall}{Precision + Recall}$ $\rightarrow$ _Moyenne harmonique entre Précision et Rappel (Utile si les classes sont déséquilibrées)._

```
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

y_pred = modele.predict(X_test)
matrice = confusion_matrix(y_test, y_pred)
acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred, average='macro') # average requis si multi-classes
rec = recall_score(y_test, y_pred, average='macro')
f1 = f1_score(y_test, y_pred, average='macro')
```

### B. Pour la Régression

Évalue l'écart entre la valeur continue prédite et la valeur réelle.

- **MSE (Mean Squared Error / Erreur Quadratique Moyenne) :** $MSE = \frac{1}{n} \sum (y_{vrai} - y_{pred})^2$
  - _Fortement pénalisée par les grandes erreurs (car mise au carré)._

```
from sklearn.metrics import mean_squared_error
mse = mean_squared_error(y_test, y_pred)
```
