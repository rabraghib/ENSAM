# Compte Rendu TP-02: Opérations de base en Text mining

## Remarques & Interpretations

### 1.1. Comptages et fréquences

- Diversité lexical text2 est 20.7 signifie que chaque mot de ce roman est utilisé en moyenne près de 21 fois.
- En moyenne, un mot est répété 13.5 fois dans Moby Dick (text1) contre 7.8 fois dans Monty Python (text6).

### 1.2. Comptage de mots dans différents documents

- Dans la catégorie 'news', le mot modal le plus fréquent est "will" (389 occurrences), tandis que dans la catégorie 'romance', c'est "could" (193 occurrences).
- Ce résultat est prévisible, car la presse relate des faits concrets ou à venir ("will"), tandis que la romance exprime souvent des possibilités, des capacités ou des émotions ("could").
- Ces différences marquées montrent que l'analyse des fréquences de mots est une approche valide et efficace pour classifier automatiquement les catégories de documents.

## Utilité des traitements et équivalents Scikit-Learn

### Comptages, Fréquences et Stopwords

- **Utilité:** La machine ne comprend pas le texte. Il faut donc transformer un texte brut en une matrice de nombres. L'élimination des stopwords permet de réduire la dimensionnalité de cette matrice et de supprimer les mots très fréquents qui n'apportent pas de valeur prédictive (bruit).

- **Équivalent sklearn:** CountVectorizer

```py
from sklearn.feature_extraction.text import CountVectorizer

corpus = [" ".join(text1)]
vectorizer = CountVectorizer(stop_words='english')
X = vectorizer.fit_transform(corpus)
```

### WordNet et Tagging

- **Utilité:** Comprendre le sens (synonymes, hiérarchie) et la grammaire (nom, verbe) pour un filtrage intelligent.

- **Équivalent sklearn:** N/A

### Stemming et Lemmatization

- **Utilité:** Réduire les mots à leur racine pour diminuer la taille du vocabulaire et regrouper les sens similaires.

- **Équivalent sklearn:** N/A

### TF-IDF

- **Utilité:** Donner plus de poids aux mots rares globalement mais fréquents dans un document précis.

- **Équivalent sklearn:** TfidfVectorizer

```py
from sklearn.feature_extraction.text import TfidfVectorizer

tfidf_vec = TfidfVectorizer(stop_words='english')
X_tfidf = tfidf_vec.fit_transform(corpus)
```
