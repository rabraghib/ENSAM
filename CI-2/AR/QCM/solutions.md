# Réponses - Examen Réalité Virtuelle et Unity

## Section 1: Réalité Virtuelle et Réalité Augmentée

**Question 1:** B - Elle transpose l'utilisateur dans un monde entièrement différent
**Question 2:** B - Rendre plus grand, plus nombreux, plus intense
**Question 3:** A, C - L'utilisateur reste en contact avec le monde réel, Elle enrichit la vision de l'utilisateur
**Question 4:** B - Video see-through
**Question 5:** B - Avec la RA, l'utilisateur reste en contact avec le monde réel

## Section 2: Types de Réalité Augmentée

**Question 6:** B - Le QR Code
**Question 7:** A, B, C - Facilement reconnu et orienté, Excellents résultats de tracking, Faible coût de calcul
**Question 8:** B - La nécessité de disposer d'une version numérique 3D fidèle de l'objet
**Question 9:** A, B, C - Variation de teintes, Contraste, Détails visuels
**Question 10:** C - RA basée sur la localisation
**Question 11:** B - Par la projection d'un faisceau de lumière artificielle sur une surface
**Question 12:** A, B, D - Difficulté à maintenir un suivi cohérent à distance, Reconnaissance complexe des surfaces réfléchissantes, Reconnaissance complexe des surfaces transparentes

## Section 3: Bibliothèques et Frameworks de RA

**Question 13:** B - Un SDK de réalité augmentée
**Question 14:** C - 3000 €
**Question 15:** B - ARKit
**Question 16:** A, B, C, D - SceneKit, Metal, Unity, Unreal Engine
**Question 17:** B - Google

## Section 4: Unity - Concepts de base

**Question 18:** B - Frames Per Second
**Question 19:** B - First Person : la caméra est le joueur ; Third Person : la caméra suit le joueur
**Question 20:** B - Tout élément de la scène
**Question 21:** C - Transform
**Question 22:** A, B, C - Position, Rotation, Échelle
**Question 23:** C - C#
**Question 24:** B - Une classe dont héritent les scripts

## Section 5: GameObjects actifs et inactifs

**Question 25:** A, B, C - Visible par les caméras (s'il possède un Renderer), Interagit avec la physique, Exécute sa logique et ses scripts
**Question 26:** B - Il reste en mémoire mais ne participe plus à la scène
**Question 27:** A, B, C - Awake(), OnEnable(), Update()
**Question 28:** B - OnDisable()
**Question 29:** B - Désactiver un GameObject désactive tous ses composants ; désactiver un composant n'affecte que ce composant

## Section 6: Événements MonoBehaviour

**Question 30:** B - Une seule fois
**Question 31:** B - Dès que le GameObject est chargé en mémoire
**Question 32:** B - Oui, chaque fois que le GameObject devient actif
**Question 33:** B - Juste avant la première frame, après Awake() et OnEnable()
**Question 34:** B - À chaque frame
**Question 35:** B - Du frame rate (FPS)
**Question 36:** B - À représenter le temps écoulé entre deux frames
**Question 37:** B - 0,02 seconde
**Question 38:** A, B, D - Gérer la physique, Appliquer des forces, Déplacer des Rigidbody
**Question 39:** A - Parce que le pas de temps est constant
**Question 40:** B - FixedUpdate() peut être appelé plusieurs fois dans une seule frame
**Question 41:** B - Après chaque Update()
**Question 42:** B - Pour le suivi de caméra
**Question 43:** B - Quand le renderer du GameObject devient visible par une caméra
**Question 44:** B - OnCollisionEnter()
**Question 45:** B - OnCollisionEnter() nécessite des colliders non-trigger ; OnTriggerEnter() nécessite des triggers
**Question 46:** B - Une seule fois, juste avant la destruction
**Question 47:** B - Lorsque l'utilisateur quitte le mode Play

## Section 7: Scripts et Variables

**Question 48:** B - Via le menu Create du panneau Project
**Question 49:** B - Cliquer sur Play sans sauvegarder le script
**Question 50:** C - Debug.Log()
**Question 51:** A - Automatiquement si elle est publique
**Question 52:** B - Un objet réutilisable que l'on peut créer dynamiquement
**Question 53:** B - Une rotation nulle (0 degré sur tous les axes)
**Question 54:** B - L'instanciation ne fonctionne pas

## Section 8: Recherche d'objets

**Question 55:** B - GameObject.Find()
**Question 56:** B - Non, uniquement sur les GameObjects actifs
**Question 57:** B - À cause du coût en performance
**Question 58:** B - GameObject.FindWithTag()
**Question 59:** B - Un tableau de GameObjects
**Question 60:** B - De trouver un composant spécifique
**Question 61:** A, B, D - Effectuer la recherche une seule fois dans Awake() ou Start(), Stocker la référence pour la réutiliser, Privilégier les références directes via l'Inspector

## Section 9: Mouvement et Input

**Question 62:** B - Il respecte le moteur physique et les collisions
**Question 63:** B - Parce que FixedUpdate() n'est pas appelé à chaque frame
**Question 64:** C - ForceMode.Impulse
**Question 65:** B - Une valeur entre -1 et 1
**Question 66:** B - Si la touche est maintenue enfoncée
**Question 67:** B - transform.Translate ignore la physique ; rb.MovePosition la respecte
**Question 68:** B - Update()
**Question 69:** C - rb.MovePosition

## Section 10: Exécution de code au démarrage

**Question 70:** B - À exécuter du code au lancement de l'éditeur Unity
**Question 71:** B - Une classe
**Question 72:** B - [InitializeOnLoad] s'applique à une classe ; [InitializeOnLoadMethod] à une méthode
**Question 73:** B - Non, ce n'est pas une API runtime
**Question 74:** B - À ajouter une commande personnalisée dans le menu Unity
**Question 75:** B - Statique

## Section 11: Physique - Colliders et Rigidbody

**Question 76:** B - Un composant qui définit la forme d'un objet pour la détection des collisions
**Question 77:** B - Non, il faut un Rigidbody pour les réactions physiques
**Question 78:** B - Un composant fournissant un moyen physique de contrôler le mouvement
**Question 79:** B - L'objet est sensible à la gravité et participe à la simulation physique
**Question 80:** B - Non, les moteurs 2D et 3D n'interagissent pas
**Question 81:** B - Le poids de l'objet dans la simulation physique
**Question 82:** B - Non, tous les objets tombent à la même vitesse sans résistance
**Question 83:** B - La résistance de l'air
**Question 84:** B - À ralentir la rotation de l'objet
**Question 85:** B - -9.81
**Question 86:** B - Dans Edit > Project Settings > Physics
**Question 87:** B - Les forces, gravité et collisions n'affectent plus l'objet
**Question 88:** B - Pour les plateformes mobiles contrôlées par script
**Question 89:** B - À lisser les mouvements entre deux mises à jour physiques

## Section 12: Collision Detection

**Question 90:** B - Discrete
**Question 91:** B - Un objet rapide peut traverser un autre objet (tunneling)
**Question 92:** B - Un test de tout le trajet parcouru entre deux mises à jour physiques
**Question 93:** B - Les colliders statiques (sans Rigidbody)
**Question 94:** C - Continuous Dynamic
**Question 95:** B - Restreignent le mouvement ou la rotation d'un Rigidbody
**Question 96:** A, B, C - Speed, Velocity, Angular Velocity
**Question 97:** B - Le Rigidbody est ignoré par la physique tant qu'il n'est pas sollicité

## Section 13: Callbacks de collision

**Question 98:** B - Au premier contact
**Question 99:** B - OnCollisionStay
**Question 100:** A - OnTriggerEnter
**Question 101:** B - Collider

## Section 14: Trigger vs Collision

**Question 102:** A, B, C - Blocage physique, Forces appliquées, Méthodes OnCollision...()
**Question 103:** A, B, C - Pas de blocage physique, Pas de forces appliquées, Méthodes OnTrigger...()
**Question 104:** B - Pour les zones de dégâts, collectibles, checkpoints
**Question 105:** B - Non, un Collider est soit collision soit trigger
**Question 106:** B - En utilisant plusieurs Colliders sur le même GameObject

## Section 15: Composants de RA dans Unity

**Question 107:** B - La Main Camera classique
**Question 108:** A, B, C - Capture le flux vidéo du monde réel, Détecte les marqueurs, Calcule la position et l'orientation de la caméra
**Question 109:** B - Le marqueur physique entre le monde réel et virtuel
**Question 110:** B - Ils apparaissent au-dessus du marqueur et suivent ses mouvements
**Question 111:** B - À recevoir uniquement les ombres pour ancrer visuellement un objet virtuel
**Question 112:** B - Shadow Receiver / AR Shadow
**Question 113:** B - À masquer visuellement les parties d'objets derrière lui sans être visible
**Question 114:** B - Il écrit dans le depth buffer pour bloquer le rendu
**Question 115:** B - ShadowPlane doit être au-dessus de l'OccluderPlane

## Section 16: Fonctions utilitaires Unity

**Question 116:** B - Appelle une méthode de manière répétée à intervalles réguliers
**Question 117:** B - InvokeRepeating("NomDeLaMethode", delaiInitial, intervalle)
**Question 118:** B - CancelInvoke("NomDeLaMethode")
**Question 119:** B - À créer (cloner) un objet à partir d'un Prefab
**Question 120:** B - Instantiate(objet, position, rotation)
**Question 121:** A, B, C - Créer des ennemis, Créer des projectiles, Générer des objets dynamiquement
**Question 122:** B - Génère une valeur aléatoire entre min et max
**Question 123:** B - max est exclus
**Question 124:** B - max est inclus

## Section 17: Questions de synthèse et cas pratiques

**Question 125:** A, B, D - rb.MovePosition pour la marche, rb.AddForce avec ForceMode.Impulse pour le saut, Lire l'input du saut dans Update() et l'appliquer dans FixedUpdate()
**Question 126:** C - Collider + Rigidbody
**Question 127:** A, B, C - Awake() en premier, OnEnable() en deuxième, Start() en troisième
**Question 128:** C - Dans Awake() ou Start()
**Question 129:** B - RA sans marqueur ou basée sur des marqueurs
**Question 130:** A, B, C - RA basée sur des marqueurs, RA sans marqueur, RA basée sur la projection
**Question 131:** B - Pour que la physique soit indépendante du framerate
**Question 132:** C - Continuous Dynamic
**Question 133:** A, B, C, D - Fabrication, Énergie, Éducation, Santé
**Question 134:** A, B, C, D - Commerce de détail, Construction, Design d'intérieur, Immobilier
**Question 135:** B - Un Collider avec Is Trigger = true
**Question 136:** B - Un Shadow Plane
**Question 137:** B - Multiplier par Time.deltaTime dans Update()
**Question 138:** C - ARKit
**Question 139:** D - ARCore
**Question 140:** A, B - [InitializeOnLoad], [InitializeOnLoadMethod]
**Question 141:** B - Freeze Rotation dans les Constraints
**Question 142:** B - [MenuItem]
**Question 143:** C - Is Kinematic
**Question 144:** C - LateUpdate()
**Question 145:** B - Faible coût de calcul permettant d'augmenter plusieurs marqueurs simultanément
**Question 146:** A, B, C - Une caméra, Un tracker (image, marqueur ou objet), Des bibliothèques logicielles
**Question 147:** B - Collider avec Is Trigger = true
**Question 148:** B - Dans Update()
**Question 149:** B - Le pas de temps constant de FixedUpdate()
**Question 150:** A, C, D - Ils doivent présenter du contraste, Ils sont moins sensibles à l'occlusion que les QR Codes, Ils nécessitent des détails visuels

---

**Total: 150 questions avec réponses vérifiées**