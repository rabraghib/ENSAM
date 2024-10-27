import sqlite3

db = sqlite3.connect('gestion.db')
db.row_factory = sqlite3.Row
cursor = db.cursor()

def create_tables():
    cursor.execute('CREATE TABLE IF NOT EXISTS formation (id INTEGER, titre TEXT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS etudiant (code INTEGER, nom TEXT, email TEXT)')
    db.commit()

def afficher():
  print("Formation Table:")
  cursor.execute('SELECT * FROM formation')
  rows = cursor.fetchall()
  for row in rows:
      print(dict(row))

  print("\nEtudiant Table:")
  cursor.execute('SELECT * FROM etudiant')
  rows = cursor.fetchall()
  for row in rows:
      print(dict(row))

def insert_formation(id2, titre):
    cursor.execute('INSERT INTO formation(id, titre) VALUES (?, ?)', (id2, titre))
    db.commit()
def modify_formation(id2, titre):
    cursor.execute('UPDATE formation SET titre = ? WHERE id = ?', (titre, id2))
    db.commit()
def supprimer_formation(id2):
    cursor.execute('DELETE FROM formation WHERE id = ?', (id2,))
    db.commit()
def insert_etudiant(code, nom, email):
    cursor.execute('INSERT INTO etudiant(code, nom, email) VALUES (?, ?, ?)', (code, nom, email))
    db.commit()

create_tables()

insert_formation(1, 'Python')
insert_formation(2, 'HTML')

insert_etudiant(1, 'Youssef', 'youssef@gmail.com') 
insert_etudiant(2, 'Sara', 'sara@gmail.com')

afficher()

print("\n##############################################\n")
insert_formation(3, 'CSS')
afficher()

print("\n##############################################\n")
modify_formation(3, 'CSS3')
afficher()

print("\n##############################################\n")
supprimer_formation(3)
afficher()

db.close()
