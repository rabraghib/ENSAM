import cv2
import numpy as np
from fonctions import dessin

# =========================================================
# Canvas
# =========================================================
h, w = 550, 1100
image = np.full((h, w, 3), 225, dtype=np.uint8)   # fond gris clair

# Couleurs (BGR)
violet = (140, 60, 55)
bleu = (210, 130, 20)

# =========================================================
# Helper polygon
# =========================================================
def poly(img, points, couleur):
    pts = np.array([points], dtype=np.int32)
    cv2.fillPoly(img, pts, couleur)
    dessin.dess_polylignes(
        img,
        pts,
        est_fermer=True,
        couleur=couleur,
        epaisseur=1,
        type_ligne=cv2.LINE_AA
    )

# =========================================================
# LOGO SYMBOL
# =========================================================

# --- petite barre bleue derrière le A
poly(image, [
    (70, 300),
    (250, 210),
    (260, 230),
    (80, 320)
], bleu)

# --- A violet (devant)

# jambe gauche
poly(image, [
    (0, 440),
    (125, 85),
    (145, 125),
    (20, 470)
], violet)

# jambe droite
poly(image, [
    (125, 85),
    (285, 470),
    (245, 470),
    (105, 135)
], violet)

# --- M bleu (derrière)

# segment gauche descendant
poly(image, [
    (270, 110),
    (380, 360),
    (405, 325),
    (295, 75)
], bleu)

# segment central montant
poly(image, [
    (380, 360),
    (490, 120),
    (515, 155),
    (405, 400)
], bleu)

# segment droit descendant
poly(image, [
    (490, 120),
    (600, 470),
    (560, 470),
    (470, 165)
], bleu)

# =========================================================
# TEXT
# =========================================================

# "ensam"
dessin.dess_text(
    image,
    "ensam",
    (600, 330),
    taille=2.4,
    couleur=violet,
    epaisseur=6,
    police=cv2.FONT_HERSHEY_SIMPLEX,
    type_ligne=cv2.LINE_AA
)

# "CASABLANCA"
dessin.dess_text(
    image,
    "CASABLANCA",
    (825, 390),
    taille=0.82,
    couleur=bleu,
    epaisseur=2,
    police=cv2.FONT_HERSHEY_SIMPLEX,
    type_ligne=cv2.LINE_AA
)

# =========================================================
# Affichage
# =========================================================
cv2.imshow("ENSAM Casablanca", image)
cv2.waitKey(0)
cv2.destroyAllWindows()