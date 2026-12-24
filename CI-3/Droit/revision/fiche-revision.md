# Droit des affaires · Réussir l’écrit

**5 questions de cours + 1 cas pratique.** Un oui ou un non sans argumentation vaut zéro. Employer les termes juridiques du cours. Aucun article à réciter.

**Ordre de révision** — Apprendre la définition ci-dessous, répondre aux cinq questions sans regarder, puis refaire les cas de TD. Ces questions reprennent les priorités de la séance de révision. Le sujet exact reste inconnu.

## 1 · Quand y a-t-il cessation des paiements ?

> **À réciter** — La cessation des paiements est l’impossibilité de faire face au **passif exigible** avec l’**actif disponible**.

| Terme            | Question à poser                      | À inclure                                                    | À écarter                                    |
| ---------------- | ------------------------------------- | ------------------------------------------------------------ | -------------------------------------------- |
| Passif exigible  | Que faut-il payer aujourd’hui ?       | Salaires dus, factures échues                                | Emprunt à rembourser le mois prochain        |
| Actif disponible | Que peut-on mobiliser immédiatement ? | Caisse, banque utilisable, créance immédiatement encaissable | Machine dont la vente prendra plusieurs mois |

**Cas** — L’entreprise doit 84 000 DH aujourd’hui. Elle a 35 000 DH en banque, 15 000 DH immédiatement encaissables et une machine de 100 000 DH sans acheteur.

- **Calcul** — 35 000 + 15 000 = 50 000 DH disponibles. Il manque 34 000 DH.
- **Réponse** — Oui, le passif exigible dépasse l’actif disponible. La machine ne permet pas de régler les dettes à l’échéance.
- **Piège** — Une perte comptable seule ne prouve pas l’impossibilité de payer.

## 2 · Comment établir une responsabilité civile ?

**Trois éléments à démontrer ensemble** — Une faute, un dommage et un lien de causalité.

| Élément   | Ce qu’il faut établir                       | Application à un capteur mal installé             |
| --------- | ------------------------------------------- | ------------------------------------------------- |
| Faute     | L’acte précis ou l’obligation inexécutée    | Le fournisseur a mal fixé le capteur.             |
| Dommage   | Un préjudice certain, personnel et justifié | L’usine justifie des frais de réparation.         |
| Causalité | En quoi la faute a provoqué ce préjudice    | Le rapport relie la panne à la mauvaise fixation. |

```mermaid
flowchart TD
 A["Qui agit contre qui ?"] --> B{"Le dommage découle-t-il d’une obligation contractuelle entre eux ?"}
 B -->|Oui| C["Responsabilité contractuelle"]
 B -->|Non| D["Responsabilité délictuelle à examiner"]
 C --> E["Faute ou manquement + dommage + lien causal"]
 D --> E
```

**Rappel complémentaire · Même installation, deux victimes**

- **L’usine cliente** agit contre son fournisseur pour mauvaise exécution du contrat. Le régime est contractuel.
- **Un visiteur blessé** agit contre ce fournisseur sans être lié à lui par contrat. Le régime est en principe délictuel.
- **Si la cause reste inconnue**, préciser quelle preuve manque. La seule succession des événements ne démontre pas la causalité.

## 3 · Le nantissement prive-t-il le commerçant de son fonds ?

> **Non.** Le nantissement est une **sûreté réelle sans dépossession**. Le fonds garantit le remboursement de la dette et le commerçant continue à l’exploiter.

```mermaid
flowchart LR
 B["Banque"] -->|Crédit| C["Commerçant"]
 C -->|Exploite| F["Fonds de commerce"]
 F -->|Garantit la dette| B
```

**TD 1.2 · La startup veut vendre son fonds**

- **Que vend-elle ?** La clientèle et les éléments cédés avec elle, notamment le nom commercial, le matériel et le droit au bail. L’immeuble reste distinct.
- **La banque devient-elle propriétaire ?** Non. La sûreté lui confère une garantie sur le fonds.
- **La vente efface-t-elle la garantie ?** Non. Signaler le nantissement dans l’acte. La banque conserve ses droits.
- **Pourquoi publier la cession ?** Pour permettre aux créanciers de faire opposition avant le versement du prix.

## 4 · Quelles sont les conditions de validité d’un contrat ?

| Condition                         | Comment la vérifier ?                                                         |
| --------------------------------- | ----------------------------------------------------------------------------- |
| **Consentement libre et éclairé** | L’accord est-il affecté par une erreur déterminante, un dol ou une violence ? |
| **Capacité**                      | Chaque partie a-t-elle l’aptitude juridique à s’engager ?                     |
| **Objet certain et licite**       | La prestation est-elle identifiable ou déterminable et autorisée ?            |
| **Cause licite**                  | La justification de l’engagement est-elle conforme au droit ?                 |

**Trois vices du consentement à distinguer**

- **Erreur** — Une partie se trompe sur un élément déterminant.
- **Dol** — Une tromperie intentionnelle provoque son accord.
- **Violence** — Une contrainte la pousse à accepter.

**Cas** — Le vendeur falsifie volontairement les capacités d’une machine. L’acheteur établit qu’il n’aurait pas signé en connaissant ses performances réelles.

- **Réponse** — Oui, le consentement peut être contesté pour dol. La fausse information était intentionnelle et déterminante dans la décision d’acheter.
- **À distinguer** — Un courriel peut prouver l’accord sur la chose et le prix. Cette preuve ne garantit pas la validité du consentement. Certains actes exigent aussi des formalités particulières.

## 5 · SARL ou SA, quelles conditions vérifier ?

**SARL** signifie société à responsabilité limitée. **SA** signifie société anonyme.

| Critère   | SARL                                   | SA                                                                |
| --------- | -------------------------------------- | ----------------------------------------------------------------- |
| Membres   | 1 à 50 associés                        | 5 actionnaires au minimum                                         |
| Capital   | Librement fixé                         | 300 000 DH minimum, ou 3 000 000 DH avec appel public à l’épargne |
| Titres    | Parts sociales                         | Actions négociables                                               |
| Direction | Un ou plusieurs gérants                | Conseil d’administration ou directoire et conseil de surveillance |
| Numéraire | Au moins ¼ au départ, solde sous 5 ans | Au moins ¼ au départ, solde sous 3 ans                            |
| Pertes    | À concurrence des apports              | À concurrence des apports                                         |

**Trois fondateurs disposent de 300 000 DH. Peuvent-ils créer une SA sans appel public à l’épargne ?**

- **Non.** Le capital minimal est atteint, mais trois actionnaires ne suffisent pas. Il en manque deux.
- Une SARL est envisageable au regard de ces deux critères.

### Du projet à la société

1. **Constituer** — Vérifier les conditions du contrat, les apports, la volonté de collaborer et le partage des résultats.
2. **Souscrire** — S’engager à fournir un apport. **Libérer** signifie l’exécuter.
3. **Immatriculer** — L’inscription au registre du commerce donne à la société sa personnalité morale.

| Apport    | Ce qui est fourni                    | Effet sur le capital                                                  |
| --------- | ------------------------------------ | --------------------------------------------------------------------- |
| Numéraire | Argent                               | Entre dans le capital                                                 |
| Nature    | Bien ou droit transférable et évalué | Entre dans le capital, intégralement libéré à la constitution en SARL |
| Industrie | Travail ou savoir-faire              | Ne forme pas le capital                                               |

**Libération du numéraire** — Pour 120 000 DH souscrits en argent, libérer au moins 30 000 DH au départ. Si seuls 30 000 DH sont versés, le solde de 90 000 DH est dû dans les cinq ans en SARL et trois ans en SA à compter de l’immatriculation.

**TD 2.1 · Mehdi veut un tiers des parts** — Deux associés apportent chacun 40 000 DH. Le travail futur de Mehdi ne lui donne pas automatiquement un tiers du capital. S’il apporte plutôt un logiciel transféré à la société et évalué à 20 000 DH, il détient 20 000 / 100 000 = **20 %**.

### Pouvoirs, dettes et votes

- **Dette sociale** — La société répond de ses dettes. Une caution personnelle engage le signataire dans les limites de sa garantie.
- **Vote ordinaire en SARL** — Plus de 50 % au premier vote en principe.
- **Modification des statuts** — Au moins 75 % en principe. Avec exactement 25 % d’opposition, les autres peuvent encore réunir 75 %.

### Dissolution, liquidation et radiation · C02, p. 25

| Étape       | Ce qui change                                                                                      | Erreur à éviter                                        |
| ----------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Dissolution | Le terme arrive, les associés décident la fin ou un juge la prononce. La liquidation s’ouvre.      | Croire que la société disparaît immédiatement.         |
| Liquidation | Le liquidateur réalise les actifs, recouvre les créances et règle les dettes.                      | Partager les biens avant de payer les créanciers.      |
| Radiation   | À la clôture de la liquidation, l’inscription de la société est supprimée du registre du commerce. | Confondre cette formalité avec le paiement des dettes. |

- **Exemple du cours** — Avec 500 000 DH disponibles et 300 000 DH de dettes, le solde éventuel à répartir est de 200 000 DH. Le paiement des créanciers passe en premier.
- **SA** — La personnalité morale subsiste pour les besoins de la liquidation jusqu’à sa clôture.
- **AquaTech, TD p. 35** — La question 2 traite de dissolution et de liquidation. La question 3 demande séparément si la société peut payer ses dettes échues.
- **À distinguer du C03** — Une société solvable peut être dissoute. En cas de cessation des paiements, le redressement judiciaire vise une entreprise encore redressable. La liquidation judiciaire correspond à une situation irrémédiablement compromise. Le vocal retire la partie sur ces procédures, mais maintient expressément la définition de la cessation des paiements.

## Cas pratique · Construire une réponse complète

**TD 2.2** — Les statuts plafonnent les engagements du gérant à 300 000 DH sans autorisation. Il signe seul un contrat de 1,2 million de DH avec un fournisseur qui ignore ce plafond. La SARL est-elle engagée ?

| Étape           | Proposition de rédaction                                                                                                         |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Qualifier       | Le gérant d’une SARL dépasse une limite statutaire interne en contractant avec un tiers.                                         |
| Donner la règle | La limitation statutaire des pouvoirs du gérant est inopposable au tiers dans ce cas.                                            |
| Appliquer       | Le fournisseur ignorait le plafond. L’absence d’autorisation concerne les rapports internes.                                     |
| Conclure        | **Oui, la SARL est engagée envers le fournisseur.** Les associés peuvent séparément mettre en cause la responsabilité du gérant. |

**Inopposable** signifie que la société ne peut pas utiliser cette clause contre le fournisseur pour échapper à son engagement.

## Autres cas du TD · Reconnaître le problème

### Concurrence · Deux raisonnements distincts

| Question        | Entente anticoncurrentielle                                         | Abus de position dominante                                                |
| --------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Qui agit ?      | Plusieurs entreprises se concertent.                                | Une entreprise exploite son pouvoir de marché.                            |
| Que démontrer ? | Un accord ou une concertation qui restreint la concurrence.         | Une position dominante et un comportement abusif.                         |
| Quels indices ? | Messages organisant une répartition des clients ou un prix minimal. | Peu de substituts, fortes barrières à l’entrée et vente liée injustifiée. |
| Quel piège ?    | Des prix identiques ne prouvent pas à eux seuls un accord.          | Une part de marché élevée ne prouve pas à elle seule un abus.             |

- **Marché pertinent** — Identifier les produits substituables et la zone géographique où les clients disposent d’alternatives.
- **TD 4.1** — Deux concurrents décident de se réserver chacun une clientèle. Leur accord supprime la rivalité pour ces clients. Il s’agit d’une entente, même sans prix commun.
- **Variante** — Un fournisseur dominant impose sans justification un second service pour accéder à une prestation indispensable. La vente liée peut caractériser un abus.
- **Autorité à saisir** — Conseil de la concurrence.

### Travail · Vérifier le motif et la procédure séparément

- **Contrat de travail** — Prestation, rémunération et subordination. Chercher qui donne les ordres, contrôle et sanctionne.
- **Employé en contrat à durée indéterminée (CDI)** — Un mois et demi d’essai initial au maximum, renouvelable une fois.
- Contrôler la catégorie du salarié, la date d’entrée et la preuve du renouvellement avant de qualifier la rupture.

**TD 5.1 · Imad** — Classé employé, il est écarté au bout de deux mois sans renouvellement de son essai. L’employeur invoque une clause de trois mois.

- **Non**, il ne peut plus rompre le contrat au titre de l’essai. La période d’un mois et demi est expirée. La rupture relève du licenciement.

**TD 5.2 · Karim** — Cinq jours consécutifs d’absence injustifiée. L’employeur le licencie immédiatement sans l’entendre.

- **Sur le fond** — Oui, ces cinq jours peuvent caractériser une faute grave si l’employeur les prouve.
- **Sur la forme** — Non, la procédure n’a pas été respectée. L’absence d’audition expose l’employeur à une contestation.
- **Procédure disciplinaire**
  1. Identifier et prouver les faits reprochés.
  2. Entendre le salarié dans les huit jours du constat, avec le délégué des salariés ou le représentant syndical de son choix.
  3. Dresser le procès-verbal de l’audition.
  4. Notifier la décision écrite et motivée dans les 48 heures suivant la décision, contre reçu ou par recommandé avec accusé de réception.
  5. Adresser une copie à l’inspection du travail.
- **Effets** — Une faute grave établie peut priver le salarié du préavis et de l’indemnité de licenciement. Une faute non grave appelle des sanctions graduées.

## Compléments du cours et des TD · Deuxième lecture

Ces repères servent à traiter les cas transversaux. Les priorités annoncées restent en tête de fiche.

### C01 · Activité commerciale et fonds

- **TD 1.1** — Acheter pour revendre est commercial par nature. La répétition des opérations en son nom et de manière indépendante caractérise le commerçant. Une vente personnelle isolée ne suffit pas.
- **Obligations** — Immatriculation, comptabilité régulière, compte bancaire dédié, obligations fiscales et sociales. L’absence d’inscription ne dispense pas des obligations.
- **Acte mixte** — Commercial pour le vendeur professionnel, civil pour le particulier qui achète pour son usage.
- **Cession du fonds** — Dans l’acte écrit, vérifier l’origine du fonds, les chiffres d’affaires et résultats, le prix, le bail et les sûretés. La publicité permet aux créanciers de faire opposition au paiement du prix.
- **Paiement** — Le chèque est payable à vue. La lettre de change donne un ordre de payer, le billet à ordre contient une promesse. L’endossement transmet le titre. L’escompte permet une avance contre frais.

### C02 · Minorité et blocage

- **Associé minoritaire** — Il peut s’informer, voter et contester une décision irrégulière. Un dividende suppose une distribution décidée et possible.
- **AquaTech** — Détenir 40 % permet de bloquer un vote nécessitant 75 %. Une mésentente ne suffit pas à elle seule pour obtenir la dissolution judiciaire. Rechercher une paralysie réelle.

### C03 · Retard, preuve et responsabilité

- **TD 3.1** — Un retard ordinaire du fournisseur reste un risque à anticiper. La force majeure suppose un événement extérieur, imprévisible et insurmontable.
- **Retard imputable** — Sur 12 jours de retard dont 3 causés par le client et prouvés, retenir 9 jours. À 1 000 DH par jour, la pénalité calculée est de 9 000 DH si la clause est valable. Vérifier la mise en demeure et éviter de compter deux fois le même préjudice.
- **TD 3.2** — Identifier le débiteur. Une caution personnelle ne couvre que la dette et les limites acceptées.
- **SmartGrid** — Une attaque informatique ne prouve pas à elle seule la force majeure. Vérifier la sécurité des données, les sauvegardes, les obligations envers la Commission nationale de contrôle de la protection des données à caractère personnel et les preuves conservées.
- **Responsabilité pénale** — Rechercher une infraction et son auteur. La réparation civile du préjudice répond à une question distincte.

### C04 · Déloyauté et non-concurrence

- **Concurrence déloyale** — Confusion, dénigrement ou parasitisme. Conserver les preuves et établir faute, préjudice et causalité pour demander réparation au tribunal.
- **TD 4.2** — L’embauche par un concurrent ne suffit pas à prouver une faute. Rechercher le détournement d’informations confidentielles ou des procédés déloyaux.
- **Clause de non-concurrence** — Vérifier l’intérêt légitime, la durée, la zone, l’activité et la proportionnalité. Dans AquaTech, dix ans sur tout le territoire dépassent potentiellement la protection de la clientèle cédée.

### C05 · Protection du salarié

- **Contrat de travail** — Prestation, salaire et subordination. Rechercher les pouvoirs de direction, de contrôle et de sanction même si le contrat utilise le mot « indépendant ».
- **Durée déterminée** — Vérifier le motif temporaire autorisé, par exemple un remplacement ou une activité saisonnière.
- **SmartGrid** — Refuser de retirer un dispositif de sécurité ne suffit pas à établir une insubordination fautive. Vérifier le motif et la procédure séparément.
- **AquaTech** — Déclarer le salarié à la Caisse nationale de sécurité sociale et cotiser. Pour un accident du travail, secourir, conserver les preuves et faire établir le certificat initial.
- **Accident** — Prévenir l’employeur le jour même ou sous 48 heures. L’employeur déclare en principe l’accident à l’assureur sous cinq jours.

**Parcours du TD** — Mini-cas 1 à 5, p. 5–28. SmartGrid, p. 29–32. AquaTech, p. 33–36. Masquer la correction et justifier chaque conclusion.

## Dernier entraînement · Masquer les réponses

1. Réciter la définition de la cessation des paiements et expliquer chaque terme.
2. Démontrer faute, dommage et causalité dans le cas du capteur.
3. Expliquer pourquoi un fonds nanti reste exploitable.
4. Donner les quatre conditions du contrat et distinguer erreur et dol.
5. Comparer SARL et SA, puis distinguer dissolution, liquidation et radiation.

**TD 01 · Pages sujet → corrigé** — Nantissement 7 → 8 · Apports 10 → 11 · Gérant 12 → 13 · Entente 20 → 21 · Essai 25 → 26 · Licenciement 27 → 28.

_Sources de cours : consignes de révision, supports C01 à C05 dans le périmètre indiqué et corrigés du TD de Me Houyam Chelaifa._

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
