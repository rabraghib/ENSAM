package TP02.EX01;

public class Cercle {
    private double x, y, rayon;
    private String couleur;

    public Cercle(double x, double y, double rayon, String couleur) {
        this.x = x;
        this.y = y;
        this.setRayon(rayon);
        this.setCouleur(couleur);
    }

    public double getRayon() {
        return rayon;
    }

    public void setRayon(double rayon) {
        try {
            this.rayon = rayon;
            if (this.rayon < 0)
                throw new ValRayonValideException();
        } catch (ValRayonValideException e) {
            this.rayon = -this.rayon;
        }
    }

    public String getCouleur() {
        return couleur;
    }

    public void setCouleur(String couleur) throws CouleurValideException {
        if (couleur == null || couleur.isEmpty()) {
            throw new NullPointerException();
        }
        if (couleur.equals("rouge")) {
            throw new CouleurValideException();
        }
        this.couleur = couleur;
    }

    public String toString() {
        return "Caracteristiques du cercle: \nx: " + x + ", y: " + y
                + ", rayon: " + rayon + ", couleur: " + couleur + "\n";
    }
}
