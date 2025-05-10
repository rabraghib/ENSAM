package TP01;

public class Personne {
    private String nom;

    int compare(Personne p) {
        return nom.compareTo(p.nom);
    }

    public Personne(String nom) {
        this.nom = nom;
    }

    String getNom() {
        return nom;
    }

    void setNom(String nom) {
        this.nom = nom;
    }

    public void sePrensenter() {
        System.out.println("Je suis une personne et je m’appelle " + nom);
    }
}