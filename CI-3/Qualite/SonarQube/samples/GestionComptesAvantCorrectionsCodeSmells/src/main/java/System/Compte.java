package system;

import java.time.LocalDate;
import java.util.Objects;

public class Compte {
    private LocalDate dateCreation;
    private int numCompte;
    private float solde;

    public Compte() {
        // Les attributs seront renseignes par les setters.
    }

    public Compte(LocalDate dateCreation, int numCompte, float solde) {
        this.dateCreation = dateCreation;
        this.numCompte = numCompte;
        this.solde = solde;
    }

    @Override
    public String toString() {
        return "Compte cree le " + dateCreation + ", NumCompte=" + numCompte + ", Solde=" + solde;
    }

    public LocalDate getDateCreation() { return dateCreation; }
    public int getNumCompte() { return numCompte; }
    public float getSolde() { return solde; }
    public void setDateCreation(LocalDate dateCreation) { this.dateCreation = dateCreation; }
    public void setNumCompte(int numCompte) { this.numCompte = numCompte; }

    public void setSolde(float solde) {
        if (solde >= 0) {
            this.solde = solde;
        }
    }

    public void debiter(float montant) {
        if (montant >= 0 && solde >= montant) {
            setSolde(solde - montant);
        }
    }

    public void crediter(float montant) {
        if (montant >= 0) {
            setSolde(solde + montant);
        }
    }

    public void virement(Compte destinataire, float montant) {
        Objects.requireNonNull(destinataire, "Le destinataire est obligatoire");
        if (montant >= 0 && solde >= montant) {
            debiter(montant);
            destinataire.crediter(montant);
        }
    }
}
