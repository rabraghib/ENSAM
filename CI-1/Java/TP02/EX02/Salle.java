package TP02.EX02;

public class Salle {
    private int capacite;
    private int nombreSpectateur;

    public Salle(int capacite) {
        this.capacite = capacite;
        this.nombreSpectateur = 0;
    }

    public void ajouterSpectateur(Spectateur s) throws SallePleineException {
        if (capacite - nombreSpectateur <= 0) {
            throw new SallePleineException();
        }
        nombreSpectateur++;
    }

    public int getCapacite() {
        return capacite;
    }

    public String toString() {
        return nombreSpectateur + "/" + capacite;
    }
}
