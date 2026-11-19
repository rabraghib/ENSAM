import sys
import re
from pyspark.sql import SparkSession

# 1. Point d'entree : la SparkSession (et son SparkContext, utilise pour les RDD)
spark = SparkSession.builder.appName("WordCount").getOrCreate()
sc = spark.sparkContext

# 2. Lecture du fichier : un RDD dont chaque element est une ligne
chemin = sys.argv[1]
lignes = sc.textFile(chemin)

# 3. Transformations (paresseuses : rien n'est calcule ici)
mots = lignes.flatMap(lambda ligne: re.findall(r"\w+", ligne.lower())) \
    .filter(lambda mot: len(mot) > 3)
paires = mots.map(lambda mot: (mot, 1))
comptes = paires.reduceByKey(lambda a, b: a + b)
tries = comptes.sortBy(lambda paire: paire[1], ascending=False)

# 4. Action : declenche reellement le calcul sur le cluster
for mot, n in tries.take(10):
    print(f"{mot:<15} {n}")

spark.stop()
