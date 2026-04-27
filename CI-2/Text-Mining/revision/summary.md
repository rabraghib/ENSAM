## 1. Concepts Fondamentaux

- **Text Mining** : Transformation d'une collection de textes (Corpus) bruts en un tableau de données (Matrice Document-Terme) exploitable par des algorithmes d'apprentissage.

- **Corpus** : Base d'apprentissage constituée de l'ensemble des documents.

- **Tokenization** : Découpage d'un flux de texte en unités plus petites (phrases, mots/tokens).

- **Matrice Document-Terme (MDT)** : Lignes = Documents, Colonnes = Termes du dictionnaire. Matrice très creuse (_sparse_).

---

## 2. Prétraitement & Réduction de la Dimensionnalité

Objectif : Réduire la taille du vocabulaire et nettoyer le bruit.

- **Nettoyage basique** : Harmonisation de la casse (minuscules), retrait de la ponctuation et des balises HTML.

- **Stopwords (Mots vides)** : Mots très fréquents non porteurs de sens (le, la, et, is, the). _À retirer sauf si la conservation de la négation est requise pour l'analyse de sentiment._

- **Stemming (Racinisation)** : Réduit le mot à sa racine de manière mécanique (ex: _voitures_ $\rightarrow$ _voitur_). La racine peut ne pas être un vrai mot. Algorithmes : _Porter_, _Lancaster_.

- **Lemmatisation** : Réduit le mot à sa forme canonique du dictionnaire en tenant compte du contexte morphosyntaxique (ex: _suis_, _es_ $\rightarrow$ _être_).

- **Filtrage par Fréquence** :
  - `min_df` : Ignore les mots trop rares (fautes de frappe).

  - `max_df` : Ignore les mots trop fréquents dans l'ensemble du corpus (ex: > 95%).

---

## 3. Représentation du Texte (Vectorisation)

### Méthodes Classiques (Basées sur la fréquence)

- **Bag of Words (BoW / Sac de Mots)** : Compte l'occurrence de chaque mot.
  - _Avantage_ : Simple, rapide, interprétable.

  - _Inconvénient_ : Ignore l'ordre des mots, les synonymes et la négation ("not good" vu comme "not" + "good").

- **N-grammes** : Séquences de $N$ termes adjacents (ex: Bigramme "not good").
  - _Avantage_ : Capture le contexte local (négation).

  - _Inconvénient_ : Explosion de la dimensionnalité de la matrice.

- **TF-IDF (Term Frequency - Inverse Document Frequency)** :
  - **TF** $f_{t,d}$ : Fréquence du terme dans le document.

  - **IDF** $\log_{10}(N/n_t)$ : Rareté du terme dans le corpus ($N$ = nb total docs, $n_t$ = nb docs avec le terme).

  - **Formule** : $TF\text{-}IDF = TF \times IDF$. Relativise le poids d'un mot par sa rareté globale.

### Word Embeddings (Plongements denses)

- **Statiques** (1 mot = 1 vecteur fixe) :
  - **Word2Vec** : Capture la géométrie du sens et les analogies via prédiction de contexte (Skip-gram ou CBOW). Problème : Ignore la polysémie (ex: "bank").

  - **GloVe** : Factorisation d'une matrice de co-occurrence globale.

  - **FastText** : Découpe les mots en sous-mots (N-grammes de caractères). _Le champion pour gérer les mots inconnus (OOV) et les fautes d'orthographe._

- **Contextuels** (Vecteur dynamique selon la phrase) :
  - **BERT (Transformers)** : Analyse bidirectionnelle du texte. Résout la polysémie, l'ironie et les négations complexes. _Inconvénient_ : Très coûteux en calcul (GPU quasi-obligatoire).

> 📊 **Benchmark (IMDb 50k - Analyse de Sentiment)** :
>
> BoW (86.1%) < TF-IDF 1-2 grams (90.1%) < BERT fine-tuné (93.9%).

---

## 4. Distances et Mesures de Similarité

- **Similarité Cosinus** : Mesure l'angle entre deux vecteurs. Normalise la différence de longueur des documents.
  - $cos(u,v) = \frac{\langle u,v \rangle}{||u||\cdot||v||}$ (Distance = $1 - cos(u,v)$)

- **Indice de Jaccard** : Basé sur l'intersection par rapport à l'union. Idéal pour les pondérations binaires.
  - $J(u,v) = \frac{|u \cap v|}{|u \cup v|}$ (Distance = $1 - J(u,v)$)

- **Distance Euclidienne** : Souvent problématique en NLP car elle est très sensible à la différence de longueur entre les documents.

---

## 5. Machine Learning en NLP

### Pipeline de Classification Supervisée

1. **Vectorisation** (`CountVectorizer` ou `TfidfVectorizer`).

2. **Sélection d'attributs / Features** : _Chi-Square, Mutual Information, Information Gain, Fisher's Score._

3. **Algorithmes courants** :
   - _Multinomial Naive Bayes_ (Excellent point de départ pour le texte).

   - _Régression Logistique_ (Performant et interprétable avec TF-IDF).

   - _SVM (Support Vector Machine)_ (Très puissant pour la classification de textes).

   - _Arbres de décision, KNN, XGBoost_.

### Évaluation des Performances

- **Matrice de Confusion** : Croise les classes réelles et prédites (TP, FP, TN, FN).

- **Accuracy (Précision globale)** : Proportion de prédictions correctes.

- **Precision (Précision)** : Sur les prédictions positives, combien sont réellement positives ?

- **Recall (Rappel)** : Sur les éléments réellement positifs, combien ont été trouvés ?

- **F1-Score** : Moyenne harmonique entre Precision et Recall (Très utile si classes déséquilibrées).

### Clustering (Non-Supervisé) : K-Means

Partitionne le corpus en $K$ clusters :

1. Initialisation de $K$ centroïdes.

2. Affectation de chaque document au centroïde le plus proche (Distance/Cosinus).

3. Recalcul des centroïdes (moyenne des vecteurs).

4. Boucle jusqu'à convergence.

---

## 6. Commandes & Code Snippets Essentiels (Python)

### A. Scikit-learn : Vectorisation et Pipeline

```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression

# 1. Bag of Words avec filtrage
vectorizer = CountVectorizer(stop_words='english', max_features=10000, binary=True)
X_train_bow = vectorizer.fit_transform(corpus_train)

# 2. TF-IDF avec N-grammes (1 à 2 mots)
tfidf_vect = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.95)
X_train_tfidf = tfidf_vect.fit_transform(corpus_train)

# 3. Création d'un Pipeline NLP
nlp_pipeline = Pipeline([
    ('vect', CountVectorizer()),
    ('tfidf', TfidfTransformer()),
    ('clf', LogisticRegression())
])
nlp_pipeline.fit(X_train, y_train)
predictions = nlp_pipeline.predict(X_test)
```

### B. Scikit-learn : Clustering (K-Means)

```python
from sklearn.cluster import KMeans

# Entraînement K-Means
model = KMeans(n_clusters=3, init='k-means++', max_iter=100)
model.fit(X_tfidf)

# Récupérer les labels (clusters)
clusters = model.labels_

# Afficher les termes principaux par cluster
order_centroids = model.cluster_centers_.argsort()[:, ::-1]
terms = vectorizer.get_feature_names_out()
for i in range(3):
    print(f"Cluster {i}:", [terms[ind] for ind in order_centroids[i, :10]])
```

### C. NLTK : Exploration Lexicale et WordNet

```python
import nltk
from nltk.corpus import stopwords, wordnet as wn

# Stopwords
stop_words_en = stopwords.words('english')

# Stemming & Lemmatisation
porter = nltk.PorterStemmer()
stemmed_word = porter.stem("distributing") # => "distribut"

wnl = nltk.WordNetLemmatizer()
lemmatized_word = wnl.lemmatize("women") # => "woman"

# POS Tagging (Rôle grammatical)
tags = nltk.pos_tag(nltk.word_tokenize("They refuse to permit us."))

# WordNet : Synonymes et Distances Sémantiques
motorcar = wn.synset('car.n.01') # Récupère le sens précis
mots_synonymes = motorcar.lemma_names() # ['car', 'auto', 'automobile', ...]
definition = motorcar.definition()

# Calcul de similarité entre deux concepts
orca = wn.synset('orca.n.01')
minke = wn.synset('minke_whale.n.01')
similarite = orca.path_similarity(minke) # Retourne un score entre 0 et 1
```

### D. Embeddings & Modèles Avancés (Gensim & Transformers)

```python
# Word2Vec via Gensim
from gensim.models import Word2Vec
# sentences = liste de listes de tokens
w2v = Word2Vec(sentences=sentences, vector_size=100, window=5, min_count=2, sg=1)

# BERT via HuggingFace (Transformers)
from transformers import AutoTokenizer, AutoModel
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
model = AutoModel.from_pretrained("distilbert-base-uncased")
```
