products = {}
history = []
sells = {}

def ajouter_produit(nom, prix, quantite, categorie):
    if nom in products:
        products[nom]['quantite'] += quantite
    else:
        products[nom] = {'prix': prix, 'quantite': quantite, 'categorie': categorie}
    print(f"Produit '{nom}' ajouté avec succès.")
    history.append(f"Ajout de {quantite} de '{nom}'")

def retirer_produit(nom, quantite):
    if nom in products and products[nom]['quantite'] >= quantite:
        products[nom]['quantite'] -= quantite
        print(f"Produit '{nom}' retiré avec succès.")
        history.append(f"Retrait de {quantite} de '{nom}'")
        sells[nom] = sells.get(nom, 0) + quantite
    else:
        print("Quantité insuffisante ou produit non trouvé.")

def valeur_totale_stock():
    valeur_totale = sum(products[nom]['prix'] * products[nom]['quantite'] for nom in products)
    print(f"Valeur totale du stock : {valeur_totale} DHs")
    return valeur_totale

def alerte_seuil_minimal(nom, seuil):
    if nom in products and products[nom]['quantite'] < seuil:
        print(f"Alerte : le stock de '{nom}' est inférieur au seuil minimal ({seuil})!")
    else:
        print(f"Stock de '{nom}' est au-dessus du seuil minimal.")

def rechercher_par_categorie(categorie):
    produits = [nom for nom, details in products.items() if details['categorie'] == categorie]
    if produits:
        print(f"Produits dans la catégorie '{categorie}': {', '.join(produits)}")
    else:
        print(f"Aucun produit trouvé dans la catégorie '{categorie}'.")

def rapport_sells():
    sells_tries = sorted(sells.items(), key=lambda x: x[1], reverse=True)
    if sells_tries:
        print("Rapport des produits les plus vendus :")
        for nom, quantite in sells_tries:
            print(f"{nom} - Ventes : {quantite}")
    else:
        print("Aucune vente enregistrée pour le moment.")

def afficher_history():
    if history:
        print("Historique des opérations :")
        for operation in history:
            print(operation)
    else:
        print("Aucune opération enregistrée pour le moment.")

while True:
    print("\n--- Menu de gestion de stock ---")
    print("1. Ajouter un produit")
    print("2. Retirer un produit")
    print("3. Calculer la valeur totale du stock")
    print("4. Alerte seuil minimal")
    print("5. Rechercher par catégorie")
    print("6. Rapport des produits les plus vendus")
    print("7. Afficher l'historique des opérations")
    print("\nAutre. Quitter")

    choix = input("Choisissez une option : ")

    match choix:
        case '1':
            nom = input("Nom du produit : ")
            prix = float(input("Prix du produit : "))
            quantite = int(input("Quantité : "))
            categorie = input("Catégorie : ")
            ajouter_produit(nom, prix, quantite, categorie)
        case '2':
            nom = input("Nom du produit : ")
            quantite = int(input("Quantité à retirer : "))
            retirer_produit(nom, quantite)
        case '3':
            valeur_totale_stock()
        case '4':
            nom = input("Nom du produit : ")
            seuil = int(input("Seuil minimal : "))
            alerte_seuil_minimal(nom, seuil)
        case '5':
            categorie = input("Catégorie à rechercher : ")
            rechercher_par_categorie(categorie)
        case '6':
            rapport_sells()
        case '7':
            afficher_history()
        case _:
            print("Au revoir!")
            break
