Ce document est une référence rapide et complète regroupant les concepts essentiels, les architectures, les interfaces et la persistance des données pour le développement mobile en Android Natif (Java) et en Flutter (Dart).

## 🤖 PARTIE 1 : ANDROID NATIF (JAVA)

### 1. 🏗️ Architecture et Fondamentaux Android

- **Couches de l'OS (Architecture) :**
  1. **Noyau Linux (Kernel) :** Pilotes (Wi-Fi, caméra, affichage), gestion mémoire et processus.

  2. **Bibliothèques (C/C++) & Runtime :** SQLite, OpenGL, WebKit. La machine virtuelle **Dalvik / ART** exécute le bytecode.

  3. **Framework d'Application :** Activity Manager, Notification Manager, Content Providers.

  4. **Applications :** Applis système (Contacts, Tél) et applications utilisateur.

- **Vocabulaire Essentiel :**
  - **SDK :** Software Development Kit (outils de dév).

  - **AVD :** Android Virtual Device (Émulateur).

  - **APK :** Fichier exécutable final de l'application.

- **Compilation :** Code Java (`.java`) ➔ Bytecode (`.class`) ➔ Outil DX ➔ Dalvik Bytecode (`.dex`) ➔ Fichier APK (avec les ressources).

### 2. 🖥️ Interface Utilisateur (UI) et Activités

- **Cycle de vie complet :** `onCreate()` ➔ `onStart()` ➔ `onResume()` ➔ **\[Activité en cours\]** ➔ `onPause()` ➔ `onStop()` ➔ `onDestroy()`.

- **Liaison UI/Code :** `setContentView(R.layout.activity_main);`

**Layouts (Conteneurs) :**

- **ConstraintLayout :** Positionnement avancé via des contraintes (fortement recommandé).

- **LinearLayout :** Aligne les éléments horizontalement ou verticalement (`android:orientation`).

- **RelativeLayout / FrameLayout / TableLayout.**

**Interactions de base (Widgets) :**

```java
// Récupération des vues via leur ID (ex: @+id/mon_bouton dans le XML)
Button btn = findViewById(R.id.mon_bouton);
TextView txt = findViewById(R.id.mon_texte);

// Gestion du Clic
btn.setOnClickListener(new View.OnClickListener() {
    public void onClick(View v) {
        txt.setText("Nouveau texte appliqué !");
    }
});
```

### 3. 🔄 Navigation et Intentions (Intents)

Les Intents lient les composants entre eux (activités, applications).

- **Intent Explicite (Lancer une activité précise) :**

  ```Java
  Intent i = new Intent(ActiviteA.this, ActiviteB.class);
  startActivity(i);
  // Optionnel : Animation de transition
  overridePendingTransition(R.anim.entree, R.anim.sortie);
  ```

- **Passer des Données :**
  - Envoi : `intent.putExtra("CLE", "Valeur");`

  - Réception : `getIntent().getStringExtra("CLE");`

- **Intent Implicite (Déléguer au système) :**

  ```Java
  Intent intentWeb = new Intent(Intent.ACTION_VIEW, Uri.parse("http://google.com"));
  Intent intentTel = new Intent(Intent.ACTION_CALL, Uri.parse("tel:0612345678"));

  ```

### 4. 🗂️ Vues Complexes : Listes, Grilles et Spinners

Nécessitent un **Adapter** (pont entre la source de données et la vue).

- **ListView :** Liste verticale.

- **GridView :** Grille 2D.

- **Spinner :** Menu déroulant.

```Java
String[] villes = {"Paris", "Rabat", "Montréal"};
ListView maListe = findViewById(R.id.liste);
// L'Adapter
ArrayAdapter<String> adapter = new ArrayAdapter<>(this, android.R.layout.simple_list_item_1, villes);
maListe.setAdapter(adapter);

// Événement au clic sur un élément
maListe.setOnItemClickListener((parent, view, position, id) -> {
    // Action...
});
```

### 5. 🔔 Notifications et Dialogues

- **Toast (Message éphémère) :**

  ```Java
  // Durée : Toast.LENGTH_SHORT ou Toast.LENGTH_LONG
  Toast.makeText(getApplicationContext(), "Message court", Toast.LENGTH_SHORT).show();

  ```

- **AlertDialog (Boîte de dialogue avec actions) :**

  ```Java
  new AlertDialog.Builder(this)
         .setTitle("Titre")
         .setMessage("Votre message")
         .setPositiveButton("OK", (dialog, which) -> { /* Action OK */ })
         .setNegativeButton("Annuler", null)
         .show();

  ```

### 6. 💾 Persistance des Données (SQLite Android)

**Méthode :** Hériter de `SQLiteOpenHelper`.

- `onCreate(SQLiteDatabase db)` : Pour exécuter le `CREATE TABLE`.

- `onUpgrade(...)` : Pour gérer les mises à jour de version (`DROP TABLE`).

**Opérations CRUD standards :**

```Java
// CREATE (Insert)
ContentValues cv = new ContentValues();
cv.put("NOM", "Valeur");
db.insert("ma_table", null, cv);

// READ (Select)
Cursor res = db.rawQuery("SELECT * FROM ma_table", null);

// UPDATE
db.update("ma_table", cv, "ID = ?", new String[]{id});

// DELETE
db.delete("ma_table", "ID = ?", new String[]{id});

```

### 7. 🗺️ Google Maps et Permissions

- **Permissions Android (`AndroidManifest.xml`) :**
  - Internet : `<uses-permission android:name="android.permission.INTERNET"/>`

  - Localisation : `ACCESS_FINE_LOCATION` ou `ACCESS_COARSE_LOCATION`

- **Google Maps (Nécessite une clé API Google Cloud) :**

  ```Java
  // Centrer et Zoomer la caméra
  mMap.moveCamera(CameraUpdateFactory.newLatLngZoom(coordonneesVille, 15));
  // Changer le type de vue
  mMap.setMapType(GoogleMap.MAP_TYPE_SATELLITE);
  // Activer la localisation de l'utilisateur
  mMap.setMyLocationEnabled(true);
  // Ajouter un marqueur personnalisé
  mMap.addMarker(new MarkerOptions().position(pos).icon(BitmapDescriptorFactory.fromResource(R.drawable.icone)));

  ```

## 🦋 PARTIE 2 : FLUTTER ET DART

Flutter est un framework cross-platform basé sur le langage **Dart**.

### 1. 🧩 Concepts Fondamentaux Flutter

- **Le Principe Roi :** **Tout est Widget** (Scaffold, Container, Text, Button, etc.).

- **Types d'états :**
  - `StatelessWidget` : Widget dont l'état ne change jamais (statique).

  - `StatefulWidget` : Widget interactif pouvant être modifié.

- **Mise à jour de l'UI :** La fonction `setState(() {})` force Flutter à redessiner l'interface d'un `StatefulWidget` (ex: pour un compteur de clics).

### 2. 📱 Widgets de Base et Mise en page

- **Structure Globale :**
  - `MaterialApp` : Le point d'entrée racine.

  - `Scaffold` : Squelette de la page (fournit `appBar`, `body`, `floatingActionButton`).

- **Organisation Spatiale :**
  - `Column` : Aligne les widgets verticalement.

  - `Row` : Aligne les widgets horizontalement.

  - `ListView` : Permet un défilement d'une liste de widgets.

- **Widgets UI :**
  - `Text("Mon Texte", style: TextStyle(fontWeight: FontWeight.bold, color: Colors.blue))`

  - `ElevatedButton(onPressed: () { /* Action */ }, child: Text("Cliquer"))`

  - `TextField()` : Zone de saisie utilisateur.

### 3. ⚡ Programmation Asynchrone

Utile pour les requêtes réseau et l'accès à la base de données.

- **Mots-clés :** `Future`, `async`, et `await`.

- Un bloc `async` met la fonction en pause au niveau d'un `await` jusqu'à la résolution d'une tâche.

### 4. 🗄️ Persistance des Données Flutter (SQLite via `sqflite`)

- **Package requis :** `sqflite` (à ajouter dans `pubspec.yaml`).

- **Design Pattern :** Utilisation du **Singleton** pour garantir une instance unique de connexion à la base de données.

**Exemple de structure d'un DatabaseHelper en Dart :**

```Dart
class DatabaseHelper {
  // Singleton
  static final DatabaseHelper instance = DatabaseHelper._init();
  static Database? _database;

  DatabaseHelper._init();

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDB('exams.db');
    return _database!;
  }

  Future<Database> _initDB(String filePath) async {
    // Initialisation et récupération du chemin du device
    // return await openDatabase(path, version: 1, onCreate: _createDB);
  }

  Future _createDB(Database db, int version) async {
    await db.execute('''
      CREATE TABLE exams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        exam_name TEXT NOT NULL
      )
    ''');
  }

  // --- CRUD ASYNCHRONE --- //

  // CREATE
  Future<int> insertExam(String name) async {
    final db = await instance.database;
    return await db.insert('exams', {'exam_name': name});
  }

  // READ
  Future<List<Map<String, dynamic>>> getExams() async {
    final db = await instance.database;
    return await db.query('exams');
  }

  // UPDATE
  Future<int> updateExam(int id, String name) async {
    final db = await instance.database;
    return await db.update('exams', {'exam_name': name}, where: 'id = ?', whereArgs: [id]);
  }

  // DELETE
  Future<int> deleteExam(int id) async {
    final db = await instance.database;
    return await db.delete('exams', where: 'id = ?', whereArgs: [id]);
  }
}
```
