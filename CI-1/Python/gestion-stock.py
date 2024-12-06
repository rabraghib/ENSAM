products = {}
history = []
sells = {}

def ajouter_produit(nom, prix, quantite, categorie):
    if nom in products:
        products[nom]['quantite'] += quantite
    else:
        products[nom] = {'prix': prix, 'quantite': quantite, 'categorie': categorie}
    history.append(f"{quantite}x'{nom}' ajouté")

def retirer_produit(nom, quantite):
    if nom in products and products[nom]['quantite'] >= quantite:
        products[nom]['quantite'] -= quantite
        history.append(f"{quantite}x'{nom}' retiré")
        sells[nom] = sells.get(nom, 0) + quantite
    else:
        print("ERROR: Quantité insuffisante ou produit non trouvé.")

def stock_total():
    return sum(products[nom]['prix'] * products[nom]['quantite'] for nom in products)


def alert_seuil_min(nom, seuil):
    if nom in products and products[nom]['quantite'] < seuil:
        print(f"ALERT: le stock de '{nom}' est inférieur au seuil minimal ({seuil})!")
    else:
        print(f"Stock de '{nom}' est suffisant.")

def search_par_categorie(categorie):
    produits = [nom for nom, details in products.items() if details['categorie'] == categorie]
    if produits:
        print(f"Produits avec catégorie '{categorie}': {', '.join(produits)}")
    else:
        print(f"Aucun produit trouvé dans la catégorie '{categorie}'.")


def rapport_sells():
    sells_tries = sorted(sells.items(), key=lambda x: x[1], reverse=True)
    if sells_tries:
        print("Produits les plus vendus:")
        for nom, quantite in sells_tries:
            print(f"{nom} - Ventes: {quantite}")
    else:
        print("Aucune vente enregistrée pour le moment.")

def afficher_history():
    if history:
        print("Historique:", *history, sep="\n")
    else:
        print("Aucune opération enregistrée pour le moment.")


print("\n--- Menu de gestion de stock ---")
print("1. Ajouter")
print("2. Retirer")
print("3. totale du stock")
print("4. Alerte seuil minimal")
print("5. Rechercher par catégorie")
print("6. Rapport des plus vendus")
print("7. Historique")
print("Autre. Quitter\n")

while True:
    choix = input("Choisissez une option : ")

    match choix:
        case '1':
            nom = input("Nom produit: ")
            prix = float(input("Prix produit: "))
            quantite = int(input("Qnt: "))
            categorie = input("Catégorie: ")
            ajouter_produit(nom, prix, quantite, categorie)
        case '2':
            nom = input("Nom du produit : ")
            quantite = int(input("Quantité à retirer : "))
            retirer_produit(nom, quantite)
        case '3':
            total = stock_total()
            print(f"La valeur total du stock: {total}")
        case '4':
            nom = input("Nom du produit : ")
            seuil = int(input("Seuil minimal : "))
            alert_seuil_min(nom, seuil)
        case '5':
            category = input("Catégorie à rechercher: ")
            search_par_categorie(category)
        case '6':
            rapport_sells()
        case '7':
            afficher_history()
        case _:
            break
