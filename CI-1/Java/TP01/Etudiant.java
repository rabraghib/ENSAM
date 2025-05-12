package TP01;

public class Etudiant extends Personne {
    private int code;
    private String universite;
    private double moyenne;

    public Etudiant(String nom, int code, String universite, double moyenne) {
        super(nom);
        this.code = code;
        this.universite = universite;
        this.moyenne = moyenne;
    }

    @Override
    public void sePrensenter() {
        System.out.println("Je suis un etudiant a " + this.universite +
                " et je m’appelle " + this.getNom());
    }

    int getCode() {
        return code;
    }

    void setCode(int code) {
        this.code = code;
    }

    void setUniversite(int universite) {
        this.universite = this.universite;
    }

    double getMoyenne() {
        return this.moyenne;
    }

    void setMoyenne(int moyenne) {
        this.moyenne = this.moyenne;
    }

    @Override
    public boolean equals(Object o) {
        Etudiant etudiant = (Etudiant) o;

        return etudiant.code == this.code;
    }
}