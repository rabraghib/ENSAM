package TP01;

public class _Main {
    public static void main(String[] args) {
        // Exercice 01
        Personne p = new Personne("Ahmed");
        p.sePrensenter();

        p.setNom("Moaad");
        p.sePrensenter();

        System.out.println();
        // Exercice 02
        Personne p2 = new Etudiant("Moh", 111, "ENSAM", 17.89);
        p2.sePrensenter();

        // Exercice 02
        GroupeEtudiants g = new GroupeEtudiants();
        g.run();
    }
}
