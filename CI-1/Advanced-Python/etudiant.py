class Etudiant:
  def __init__(self, matricule, nom, prenom, note):
    self.matricule = matricule 
    self.nom = nom 
    self.prenom = prenom 
    self.note = note
  def afficher(self):
    print("matricule: ", self.matricule, "nom: ", self.nom, "prenom: ", self.prenom, "note: ", self.note)
  
etudiants = [
  Etudiant(786, "Sabiri", "Ahmed", 10),
  Etudiant(3534, "Akhnouch", "Aziz", 20)
]

for i in range(len(etudiants)):
  print(f"Etudiant {i}:")
  etudiants[i].afficher()
  print("")


sumNote = 0

for etudiant in etudiants:
  sumNote += etudiant.note 

noteMoyeene = sumNote / len(etudiants)

print("Sum Note:", sumNote)
print("Note moyenne:", noteMoyeene)
