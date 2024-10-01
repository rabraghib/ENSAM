class Etudiant:
  def __init__(self, matricule, nom, prenom, notes):
    self.matricule = matricule 
    self.nom = nom 
    self.prenom = prenom 
    self.notes = notes
  def afficher(self):
    print("matricule: ", self.matricule, "nom: ", self.nom, "prenom: ", self.prenom, "note: ", self.getNoteMoyeene())

  def getNoteMoyeene(self):
    sumNote = 0
    sumCoff = 0
    for matier in self.notes:
      sumNote += self.notes[matier][0] * self.notes[matier][1]
      sumCoff += self.notes[matier][1]

    return sumNote / sumCoff



e1 = Etudiant(786, "Saddam", "Hessein", {
  'Algebre': (15, 1),
  'Analyse': (20, 7),
  'Thermo': (0, 1),
})

print("Etudiant 1:")
e1.afficher()
