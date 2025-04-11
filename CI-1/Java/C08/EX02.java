package C08;

import java.util.*;


class LivreComparator implements Comparator<Livre> {
    @Override
    public int compare(Livre a, Livre b) {
        int comp = a.titre.compareToIgnoreCase(b.titre);
        if (comp == 0) {
            return a.pubYear - b.pubYear;
        }
        return comp;
    }
}


public class EX02 {
    public static void main(String[] args) {
        List<Livre> livres = new ArrayList<Livre>();

        livres.add(new Livre("A Song of Ice and Fire", "George R.R Martin", 1996));
        livres.add(new Livre("Book 2", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 3", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 4", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 5", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 12", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 13", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 14", "Ahmed Ahmed", 1990));
        livres.add(new Livre("Book 15", "Ahmed Ahmed", 1990));

        for (Livre livre : livres) {
            livre.affiche();
        }

        System.out.println();

        livres.sort(new LivreComparator());

        System.out.println();

        Scanner sc = new Scanner(System.in);
        System.out.print("Recherche par titre : ");
        String titre = sc.nextLine();
        boolean isFound = false;
        for (Livre livre : livres) {
            if (livre.titre.trim().equalsIgnoreCase(titre.trim())) {
                livre.affiche();
                isFound = true;
                System.out.print("Supprime? ");
                boolean delete = sc.nextBoolean();
                if (delete) livres.remove(livre);
            }
        }
        if (!isFound) {
            System.out.println("Le titre " + titre + " n'existe pas");
        }

        System.out.println();

        Set<String> auteurs = new HashSet<String>();
        for (Livre livre : livres) auteurs.add(livre.auteur);
        System.out.println("Auteurs: ");
        for (String auteur : auteurs) System.out.println("\t" + auteur);

        System.out.println();

        Map<String, Integer> livresParAuteur = new HashMap<String, Integer>();
        for (Livre livre : livres) {
            if (!livresParAuteur.containsKey(livre.auteur)) {
                livresParAuteur.put(livre.auteur, 0);
            }
            final Integer count = livresParAuteur.get(livre.auteur);
            livresParAuteur.put(livre.auteur, count + 1);
        }
        System.out.println("Livres: ");
        for (String auteur : livresParAuteur.keySet()) {
            System.out.println("\t" + auteur + "\t-\t" + livresParAuteur.get(auteur));
        }



    }
}
