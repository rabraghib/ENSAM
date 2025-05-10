package TP02;

import TP02.EX01.Cercle;
import TP02.EX02.Cinema;
import TP02.EX02.Spectateur;

public class _Main {
    public static void main(String[] args) {
        System.out.println("Ex01 -----------------------------");
        Cercle c = new Cercle(5, 4, -1, "blue");
        System.out.println(c.toString());

        c.setCouleur("yellow");
        System.out.println(c.toString());
        // Throws Exception:
        // c.setCouleur("rouge");
        // c.setCouleur("");
        // c.setCouleur(null);

        System.out.println("Ex02 -----------------------------");
        Cinema cinema = new Cinema();
        cinema.afficher();

        cinema.placer(new Spectateur());
        cinema.placer(new Spectateur());
        cinema.placer(new Spectateur());
        cinema.placer(new Spectateur());
        cinema.placer(new Spectateur());
        cinema.afficher();

    }
}
