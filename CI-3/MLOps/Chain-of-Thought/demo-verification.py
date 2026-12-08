#!/usr/bin/env python3
"""
Démo — Vérifier une chaîne de pensée avec des outils


La chaîne de pensée du modèle est préparée à l'avance (erreur volontaire),
pour que la démo soit reproductible. Les vérifications, elles, tournent vraiment.

Lancer :   python3 demo_verification.py
Options :  --sans-pause    tout afficher d'un coup (sans appuyer sur Entrée)
           --sans-couleur  pas de couleurs (si le terminal les affiche mal)

Aucune bibliothèque à installer, pas d'Internet, pas de clé API.
"""

import sys
from decimal import Decimal as D

PAUSE = "--sans-pause" not in sys.argv
COULEUR = "--sans-couleur" not in sys.argv and sys.stdout.isatty()


# ── Affichage ──────────────────────────────────────────────────────────────
def c(texte, code):
    return f"\033[{code}m{texte}\033[0m" if COULEUR else texte

def rouge(t): return c(t, "1;31")
def vert(t):  return c(t, "1;32")
def gras(t):  return c(t, "1")
def gris(t):  return c(t, "90")

def nombre(x):
    """Écrit un nombre à la française : 2.50 -> 2,50 ; 288.00 -> 288."""
    x = D(x)
    if x == x.to_integral():
        return str(int(x))
    return f"{x:.2f}".replace(".", ",")

def py(x):
    """Écrit un nombre comme en Python : 2.50 -> 2.5 ; 36 -> 36."""
    x = D(x)
    return str(int(x)) if x == x.to_integral() else f"{x.normalize():f}"

def titre(t):
    print()
    print(gras("━" * 64))
    print(gras(f"  {t}"))
    print(gras("━" * 64))

def pause():
    if PAUSE:
        input(gris("\n  [Entrée pour continuer]"))


# ── Le problème ────────────────────────────────────────────────────────────
ENONCE = ("On entraîne un modèle pendant 36 heures sur 8 GPU loués 2,50 $ "
          "l'heure chacun.\n  Le fournisseur cloud accorde 20 % de remise. "
          "Combien coûte l'entraînement ?")

HEURES, GPU, PRIX, REMISE = D("36"), D("8"), D("2.50"), D("20")

# Une étape = (nom, a, opération, b, résultat écrit par le modèle)
# a et b sont soit un nombre, soit ("étape", n) = le résultat de l'étape n.
CHAINE_DU_MODELE = [
    ("GPU-heures",   HEURES,      "×", GPU,         D("268")),   # ← erreur volontaire
    ("Coût brut",    ("étape", 1), "×", PRIX,        D("670")),
    ("Remise 20 %",  ("étape", 2), "×", D("0.20"),   D("134")),
    ("Coût final",   ("étape", 2), "−", ("étape", 3), D("536")),
]

# Ce que le modèle renvoie après le retour précis de l'outil (préparé à l'avance)
CHAINE_CORRIGEE = [
    ("GPU-heures",   HEURES,      "×", GPU,         D("288")),
    ("Coût brut",    ("étape", 1), "×", PRIX,        D("720")),
    ("Remise 20 %",  ("étape", 2), "×", D("0.20"),   D("144")),
    ("Coût final",   ("étape", 2), "−", ("étape", 3), D("576")),
]

OPERATIONS = {"×": lambda a, b: a * b, "−": lambda a, b: a - b}


def valeur(x, chaine):
    """Valeur d'une donnée telle que le modèle l'a écrite."""
    if isinstance(x, tuple):
        return chaine[x[1] - 1][4]
    return x

def afficher_chaine(chaine):
    for i, (nom, a, op, b, res) in enumerate(chaine, 1):
        dollar = "" if i == 1 else " $"
        print(f"  {i}. {nom:<12} {nombre(valeur(a, chaine))} {op} "
              f"{nombre(valeur(b, chaine))} = {gras(nombre(res) + dollar)}")


# ── Outil 1 : la calculatrice (vérifie CHAQUE étape → localise) ────────────
def calculatrice(chaine, bavard=True):
    """
    v(sᵢ) = vrai si le calcul de l'étape i est juste.
    Renvoie k = le plus petit i tel que v(sᵢ) = faux (None si tout est juste).
    """
    premiere_erreur = None
    for i, (nom, a, op, b, res) in enumerate(chaine, 1):
        va, vb = valeur(a, chaine), valeur(b, chaine)
        juste = OPERATIONS[op](va, vb)
        calcul_ok = (juste == res)
        # L'étape utilise-t-elle le résultat d'une étape déjà fausse ?
        sources = [x[1] for x in (a, b) if isinstance(x, tuple)]
        donnee_fausse = premiere_erreur is not None and any(
            s >= premiere_erreur for s in sources)

        if not calcul_ok and premiere_erreur is None:
            premiere_erreur = i
        if not bavard:
            continue

        ligne = f"  Étape {i} : {nombre(va)} {op} {nombre(vb)} = {nombre(res)}"
        if not calcul_ok:
            print(f"{ligne:<44}" + rouge(f"✗ faux (calculatrice : {nombre(juste)})")
                  + (rouge("   ← PREMIÈRE ERREUR") if premiere_erreur == i else ""))
        elif donnee_fausse:
            print(f"{ligne:<44}" + vert("✓ calcul juste") + rouge(", mais donnée fausse"))
        else:
            print(f"{ligne:<44}" + vert("✓ calcul juste"))
    return premiere_erreur


# ── Outil 2 : l'exécution de code (vérifie le RÉSULTAT → détecte) ──────────
CODE_ECRIT_PAR_LE_MODELE = "36 * 8 * 2.50 * (1 - 0.20)"

def execution_de_code(reponse_du_modele):
    print(f"  Code écrit par le modèle  :  {gras(CODE_ECRIT_PAR_LE_MODELE)}")
    resultat = D(str(eval(CODE_ECRIT_PAR_LE_MODELE, {"__builtins__": {}})))
    print(f"  L'ordinateur l'exécute    →  {gras(nombre(resultat))}")
    print(f"  Réponse de la chaîne      →  {gras(nombre(reponse_du_modele))}")
    if resultat == reponse_du_modele:
        print("  " + vert("✓ La réponse est juste."))
        return True
    print("  " + rouge(f"✗ Réponse fausse ({nombre(resultat)} ≠ {nombre(reponse_du_modele)})")
          + gris("   … mais on ne sait pas à quelle étape."))
    return False


# ── Outil 3 : les tests unitaires (cas connus → détectent) ─────────────────
def cout_entrainement_du_modele(heures, gpu, prix, remise_pct):
    """Fonction écrite par le modèle : elle retire 20 $ au lieu de 20 %."""
    brut = heures * gpu * prix
    return brut - remise_pct                      # ← erreur de formule

def cout_entrainement_corrige(heures, gpu, prix, remise_pct):
    """Fonction après correction."""
    brut = heures * gpu * prix
    return brut * (1 - remise_pct / D(100))

TESTS = [
    # (heures, gpu, prix, remise %, résultat attendu, commentaire)
    (D(36), D(8), D("2.50"), D(20), D(576), "notre énoncé"),
    (D(10), D(4), D("2.50"), D(50), D(50),  "« test chanceux » : 50 % de 100 $ = 50 $"),
    (D(24), D(4), D("3.00"), D(25), D(216), "un autre cas"),
]

def tests_unitaires(fonction):
    reussis = 0
    for h, g, p, r, attendu, note in TESTS:
        obtenu = fonction(h, g, p, r)
        appel = f"cout_entrainement({py(h)}, {py(g)}, {py(p)}, {py(r)})"
        if obtenu == attendu:
            reussis += 1
            etat = vert(f"✓ réussi   (attendu {nombre(attendu)}, obtenu {nombre(obtenu)})")
        else:
            etat = rouge(f"✗ échoué   (attendu {nombre(attendu)}, obtenu {nombre(obtenu)})")
        print(f"  {appel:<36} {etat}  {gris(note)}")
    total = len(TESTS)
    bilan = f"{reussis}/{total} tests réussis"
    print("  " + (vert(bilan) if reussis == total else rouge(bilan)))
    return reussis, total


# ── La démo ────────────────────────────────────────────────────────────────
def main():
    titre("L'énoncé")
    print(f"  {ENONCE}")
    print()
    print(gras("  CoT") + gris("  (préparée à l'avance, erreur volontaire)"))
    afficher_chaine(CHAINE_DU_MODELE)
    pause()

    titre("Outil 1 — Calculatrice : on vérifie chaque étape")
    k = calculatrice(CHAINE_DU_MODELE)
    print("\n  " + rouge(f"→ Erreur LOCALISÉE : étape {k}.") +
          gris("  Les étapes suivantes sont justes… sur une donnée fausse."))
    pause()

    titre("Outil 2 — Exécution de code : on vérifie le résultat")
    execution_de_code(CHAINE_DU_MODELE[-1][4])
    print("\n  " + gras("→ Le code DÉTECTE l'erreur, mais ne la localise pas."))
    pause()

    titre("Outil 3 — Tests unitaires : la fonction écrite par le modèle")
    tests_unitaires(cout_entrainement_du_modele)
    print("\n  " + gras("→ Les tests DÉTECTENT l'erreur.") +
          gris("  Attention : le test chanceux passe avec une fonction fausse."))
    pause()

    titre("Boucle vérifier → corriger  (au maximum N = 3 essais)")
    essais = [CHAINE_DU_MODELE, CHAINE_CORRIGEE]
    N = 3
    for essai, chaine in enumerate(essais[:N], 1):
        k = calculatrice(chaine, bavard=False)
        if k is None:
            print(f"  Essai {essai} : " + vert("toutes les étapes sont justes ✓"))
            break
        nom, a, op, b, res = chaine[k - 1]
        juste = OPERATIONS[op](valeur(a, chaine), valeur(b, chaine))
        retour = (f"« Étape {k} incorrecte : {nombre(valeur(a, chaine))} {op} "
                  f"{nombre(valeur(b, chaine))} = {nombre(juste)}, pas {nombre(res)}. "
                  f"Reprends à partir de l'étape {k}. »")
        print(f"  Essai {essai} : première erreur à l'étape {k}")
        print(f"  Retour précis envoyé au modèle : {gras(retour)}")
        print()
    pause()

    titre("Re-vérification de la chaîne corrigée")
    afficher_chaine(CHAINE_CORRIGEE)
    print()
    calculatrice(CHAINE_CORRIGEE)
    print()
    execution_de_code(CHAINE_CORRIGEE[-1][4])
    print()
    tests_unitaires(cout_entrainement_corrige)
    print("\n  " + vert("→ 4 étapes vérifiées ✓   3 tests réussis ✓   en une seule correction."))
    print(gris("  L'outil trouve où est l'erreur. Le modèle sait la corriger.\n"))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
