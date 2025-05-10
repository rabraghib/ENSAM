package TP02.EX02;

public class Cinema {
    private int currentIdx = 0;
    private Salle[] salles = new Salle[10];

    public Cinema() {
        salles[currentIdx] = new Salle(3);
    }

    public Salle placer(Spectateur s) {
        try {
            Salle salle = salles[currentIdx];
            salle.ajouterSpectateur(s);
            return salle;
        } catch (SallePleineException e) {
            this.salles[++currentIdx] = new Salle(3);
            return this.placer(s);
        }
    }

    public void afficher() {
        for (int i = 0; i <= currentIdx; i++) {
            System.out.println("Salle " + i + ": " + salles[i].toString());
        }
        System.out.println();
    }
}
