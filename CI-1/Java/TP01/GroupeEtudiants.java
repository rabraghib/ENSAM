package TP01;

import java.util.Scanner;

public class GroupeEtudiants {
    private int idx = -1;
    private Etudiant[] etudiants = new Etudiant[100];

    public Etudiant rechercher(int code) {
        for (Etudiant etudiant : etudiants) {
            if (etudiant.getCode() == code) {
                return etudiant;
            }
        }
        return null;
    }

    public void ajouter(Etudiant etudiant) {
        if(idx > 98) {
            throw new Error("max etudiants est 100!");
        }
        idx++;
        etudiants[idx] = etudiant;
    }

    public void changeNom(int code, String nom) {
        Etudiant etudiant = rechercher(code);
        if (etudiant == null) {
            throw new Error("etudiant n'existe pas");
        }
        etudiant.setNom(nom);
    }

    public void afficher() {
        for (int i = 0; i <= idx; i++) {
            System.out.println(i + ": " + etudiants[i].getNom());
        }
    }

    public double moyenne() {
        double moyenne = 0;
        for (int i = 0; i <= idx; i++) {
            moyenne+= etudiants[i].getMoyenne();
        }
        return moyenne / (idx + 1);
    }

    public void run() {
        int choice;
        do {
            System.out.println();
            System.out.println("Choisir:");
            System.out.println("\t 0: pour rechercher un etudiant");
            System.out.println("\t 1: pour ajouter un etudiant");
            System.out.println("\t 2: pour afficher tous les etudiants");
            System.out.println("\t 3: pour afficher moyenne general ");
            System.out.println("\t 4: pour exit");
            Scanner sc = new Scanner(System.in);
            choice = sc.nextInt();
            switch (choice) {
                case 0:
                    System.out.print("Entrez code: ");
                    int code2 = sc.nextInt();
                    Etudiant etudiant = rechercher(code2);
                    if (etudiant == null) {
                        System.out.println("Etudiant n'existe pas");
                    } else {
                        etudiant.sePrensenter();
                    }
                    break;
                case 1:
                    sc.nextLine();
                    System.out.print("Entrez nom: ");
                    String nom = sc.nextLine();
                    System.out.print("Entrez code: ");
                    int code1 = sc.nextInt();
                    sc.nextLine();
                    System.out.print("Entrez universite: ");
                    String universite = sc.nextLine();
                    System.out.print("Entrez moyenne: ");
                    double moyenne = sc.nextDouble();
                    ajouter(new Etudiant(nom, code1, universite, moyenne));
                    break;
                case 2:
                    System.out.println("List des etudiants: ");
                    afficher();
                    break;
                case 3:
                    System.out.println("Moyenne general: " + moyenne());
                    break;
                case 4:
                    sc.close();
            }
        } while (choice != 4);
    }

}
