
public class Exercice {
    public static void main(String[] args) {
        int n = 20;
        int[] tab = new int[n];
        for (int i = 0; i < n; i++) {
            tab[i] = (int) (Math.random() * 40) - 20;
        }
        System.out.println("Tab: ");
        Exercice.print(tab);

        System.out.println();
        // Sort
        Exercice.sort(tab);
        System.out.println("Sorted Tab: ");
        Exercice.print(tab);

        System.out.println();
        // Split
        int nNegative = 0;
        for (int i = 0; i < n; i++) {
            if (tab[i] < 0)
                nNegative++;
        }
        int nPositive = n - nNegative;
        int[] tabNegative = new int[nNegative];
        int[] tabPositive = new int[nPositive];
        Exercice.split(tab, tabNegative, tabPositive);
        System.out.println("Negative Tab: ");
        Exercice.print(tabNegative);
        System.out.println("Positive Tab: ");
        Exercice.print(tabPositive);

        System.out.println();
        // Rempir Tab
        int[] tab2 = Exercice.remplirTablau(10);
        System.out.println("Remplir Tab: ");
        Exercice.print(tab2);
        Exercice.affiche(tab2);

        System.out.println();
        // Combinations
        String[] comb = Exercice.genererCombinaisons("abc");
        System.out.println("Combinaisons: ");
        for (int i = 0; i < comb.length; i++) {
            System.out.println(comb[i]);
        }
    }

    public static void print(int[] tab) {
        for (int i = 0; i < tab.length; i++) {
            System.out.print(tab[i] + " ");
        }
        System.out.println();
    }

    public static void sort(int[] tab) {
        for (int i = 0; i < tab.length; i++) {
            for (int j = 0; j < tab.length - 1 - i; j++) {
                if (tab[j] > tab[j + 1]) {
                    int temp = tab[j];
                    tab[j] = tab[j + 1];
                    tab[j + 1] = temp;
                }
            }

        }
    }

    public static void split(int[] tab, int[] tabNegative, int[] tabPositive) {
        int j = 0;
        int k = 0;
        for (int i = 0; i < tab.length; i++) {
            if (tab[i] < 0) {
                tabNegative[j] = tab[i];
                j++;
            } else {
                tabPositive[k] = tab[i];
                k++;
            }
        }
    }

    public static int[] remplirTablau(int n) {
        int[] tab = new int[n];
        for (int i = 0; i < n; i++) {
            tab[i] = i + 5;
        }
        return tab;
    }

    public static void affiche(int[] tab) {
        if (tab.length < 2)
            return;
        System.out.println("Avant dernier: " + (tab[tab.length - 2]));
    }

    public static String[] genererCombinaisons(String chaine) {
        int n = chaine.length();
        if (n == 0)
            return new String[0];
        if (n == 1)
            return new String[] { chaine };
        String[] result = new String[Exercice.factorial(n)];
        int k = 0;
        for (int i = 0; i < n; i++) {
            String c = chaine.substring(i, i + 1);
            String newChaine = chaine.substring(0, i) + chaine.substring(i + 1);
            String[] res = genererCombinaisons(newChaine);
            for (int j = 0; j < res.length; j++) {
                result[k] = c + res[j];
                k++;
            }
        }
        return result;
    }

    public static int factorial(int number) {
        int result = 1;
        for (int factor = 2; factor <= number; factor++) {
            result *= factor;
        }
        return result;
    }
}
