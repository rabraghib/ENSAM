class Vehicule:
  def __init__(self, annee, prix):
    self.annee_achat = annee
    self.prix_achat = prix
    self.calcule_prix()
  
  def affiche(self):
    print("")
    print("Annee d'achat: ", self.annee_achat)
    print("Prix d'achat: ", self.prix_achat)
    print("Prix courant: ", self.prix_courant)

  def calcule_prix(self):
    self.prix_courant = (1 - (2015 - self.annee_achat) * 0.1) * self.prix_achat

class Camion(Vehicule):
  def __init__(self, annee, prix, vol):
    Vehicule.__init__(self, annee, prix)
    self.volume = vol
    self.calcule_prix()

  def affiche(self):
    Vehicule.affiche(self)
    print("Volume: ", self.volume)
  
  def calcule_prix(self):
    self.prix_courant = (1 - (0.1 * self.volume / 1000)) * self.prix_achat
