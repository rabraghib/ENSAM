# TD 1 — Paradigme MapReduce

## 01 | Nombre d’accès par page

Chaque ligne du journal représente un accès. On conserve l’URL complète, paramètres inclus.

### Les phases de MapReduce

| Phase | Rôle |
| --- | --- |
| Split | Répartir les données en unités de travail. |
| Map | Produire un couple (clé, valeur) par accès. |
| Shuffle & Sort | Trier les clés et regrouper les valeurs de chaque clé. |
| Reduce | Additionner les valeurs de chaque page. |
| Output | Enregistrer les résultats. |

### Map

~~~
À partir de la ligne faire :
    page = ligne.split(" ")[0]
    Émettre(page, 1)
~~~

### Reduce

~~~
Pour chaque (clé, valeurs) dans Group :
    somme = 0
    Pour chaque val dans valeurs :
        somme = somme + val
    Émettre(clé, somme)
~~~

### Exemple de traitement

~~~
Map
    (/index.html, 1)
    (/contact.html, 1)
    (/index.html, 1)

Shuffle & Sort
    (/contact.html, [1])
    (/index.html, [1, 1])

Reduce
    (/contact.html, 1)
    (/index.html, 2)
~~~

## 02 | Données météorologiques

On calcule le minimum, la moyenne et le maximum des précipitations et des températures pour chaque station et chaque année.

### Map

~~~
À partir de la ligne faire :
    station, temp, precip, wind, year = ligne.split(",")
    temp = nombre(temp)
    precip = nombre(precip)
    Émettre((station, year), [temp, precip])
~~~

La clé (station, year) sépare les années d’une même station. La vitesse du vent ne sert pas au calcul.

### Reduce

~~~
Pour chaque (clé, valeurs) dans Group :
    minT = +∞
    maxT = -∞
    sommeT = 0

    minP = +∞
    maxP = -∞
    sommeP = 0
    n = 0

    Pour chaque val dans valeurs :
        minT = min(minT, val[0])
        maxT = max(maxT, val[0])
        sommeT = sommeT + val[0]

        minP = min(minP, val[1])
        maxP = max(maxP, val[1])
        sommeP = sommeP + val[1]
        n = n + 1

    moyT = sommeT / n
    moyP = sommeP / n
    Émettre(clé, [minP, moyP, maxP, minT, moyT, maxT])
~~~

### Exemple pour la station S1 en 2025

~~~
Valeurs reçues : [[12, 4], [18, 0], [15, 2]]
Résultat       : ((S1, 2025), [0, 2, 4, 12, 15, 18])
~~~

## 03 | Jointure clients et commandes

Les deux fichiers utilisent la même clé, id_client. Le dernier champ de chaque valeur indique son fichier d’origine.

| Fichier | Clé | Valeur |
| --- | --- | --- |
| clients.txt | id_client | [nom, ville, "client"] |
| commandes.txt | id_client | [montant, id_commande, "commande"] |

### Map

~~~
À partir de la ligne faire :
    Si fichier = "commandes.txt" :
        id_client, id_commande, montant = ligne.split(",")
        Émettre(id_client, [montant, id_commande, "commande"])

    Si fichier = "clients.txt" :
        id_client, nom, ville = ligne.split(",")
        Émettre(id_client, [nom, ville, "client"])
~~~

### Reduce

~~~
Pour chaque (clé, valeurs) dans Group :
    nom = ""
    ville = ""

    Pour chaque val dans valeurs :
        Si val[2] = "client" :
            nom = val[0]
            ville = val[1]

    Pour chaque val dans valeurs :
        Si val[2] = "commande" :
            Émettre(val[1], [nom, ville, val[0]])
~~~

Les valeurs peuvent arriver dans n’importe quel ordre. On suppose ici qu’on peut parcourir la liste deux fois, d’abord pour trouver le client, puis pour émettre ses commandes.

### Résultat pour les deux fichiers du TD

~~~
1001, Ahmed, Casablanca, 250
1002, Sara, Rabat, 120
1003, Ahmed, Casablanca, 450
1004, Youssef, Mohammedia, 300
1005, Sara, Rabat, 180
1006, Ahmed, Casablanca, 200
~~~

Salma (C04) n’a passé aucune commande. Elle ne produit donc aucune ligne.

## 04 | Nombre d’amis en commun

Si B et C figurent dans la liste des amis de A, alors A est un ami commun de B et C. On émet donc une fois chaque paire distincte de la liste.

### Map

~~~
À partir de la ligne faire :
    utilisateur, liste = ligne.split("→")
    amis = liste.split(",")
    Supprimer les espaces autour de chaque nom dans amis

    Pour i de 0 à taille(amis) - 2 :
        Pour j de i + 1 à taille(amis) - 1 :
            u1 = min(amis[i], amis[j])
            u2 = max(amis[i], amis[j])
            Émettre((u1, u2), 1)
~~~

Le tri des deux noms donne la même clé pour (B, C) et (C, B). La boucle commence à i + 1 pour éviter les doublons et les paires comme (B, B).

### Reduce

~~~
Pour chaque (clé, valeurs) dans Group :
    compteur = 0
    Pour chaque val dans valeurs :
        compteur = compteur + val
    Émettre(clé, compteur)
~~~

### Exemple et résultats du TD

La ligne A → B, C, D produit ((B, C), 1), ((B, D), 1) et ((C, D), 1). Les lignes de D et E produisent aussi la paire (B, C), qui totalise donc trois amis communs.

| Paire | Amis communs | Nombre |
| --- | --- | --- |
| (A, B) | C, D | 2 |
| (A, C) | B, D | 2 |
| (A, D) | B, C | 2 |
| (A, E) | B, C, D | 3 |
| (B, C) | A, D, E | 3 |
| (B, D) | A, C, E | 3 |
| (B, E) | C, D | 2 |
| (C, D) | A, B, E | 3 |
| (C, E) | B, D | 2 |
| (D, E) | B, C | 2 |

Pour deux utilisateurs distincts, une paire absente du résultat indique zéro ami commun.
