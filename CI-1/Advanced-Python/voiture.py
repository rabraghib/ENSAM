class Voiture:
  def __init__(self,code,marque,puissance,kilo):
    self.code = code
    self.marque = marque
    self.puissance = puissance
    self.kilo = kilo

  def mod_puiss(self, puissance):
    self.puissance = puissance
  def mod_kilo(self, kilo):
    self.kilo = kilo
  def afficher(self):
    print("-> code= ", self.code,"; marque= ", self.marque,"; puissance= ", self.puissance,"; kilo= ", self.kilo)
  
V1 = Voiture(1, "Toyota", 2000, 16)
V2 = Voiture(2, "Dacia", 99900, 760)
V3 = Voiture(3, "Audi", 777, 9712389)

print("Voiture 1:")
V1.afficher()

print("Voiture 2:")
V2.afficher()

V1.mod_puiss(102102901)
V1.mod_kilo(927389)
print("Voiture 1 Modified:")
V1.afficher()