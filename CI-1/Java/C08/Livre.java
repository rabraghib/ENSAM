package C08;

public class Livre {
    public String titre;
    public String auteur;
    public int pubYear;

    Livre(String titre, String auteur, int pubYear) {
        this.titre = titre;
        this.auteur = auteur;
        this.pubYear = pubYear;
    }

    void affiche() {
        System.out.println(titre + "\t-\t" + auteur + "\t-\t" + pubYear);
    }
}
