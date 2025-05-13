public class Main {
  public static void main(String[] args) {
    int n = 20;
    int[] table = new int[n];
    for (int i = 0; i < n; i++) {
      table[i] = (int) (Math.random() * 40) - 20;
    }

    for (int x : table) {
      System.out.print(x + " ");
    }
    System.out.println();

    int[] tab2 = new int[n];
    int j = 0;
    for (int x : table) {
      boolean isDuplicate = false;
      for (int k = 0; k < j; k++) {
        if (x == tab2[k]) {
          isDuplicate = true;
          break;
        }
      }
      if (!isDuplicate) {
        tab2[j] = x;
        j++;
      }
    }

    for (int i = 0; i < j; i++) {
      System.out.print(tab2[i] + " ");
    }
    System.out.println();

    for (int i = 0; i < n; i++) {
      for (int k = 0; k < n - 1; k++) {
        if (table[k] > table[k + 1]) {
          int temp = table[k];
          table[k] = table[k + 1];
          table[k + 1] = temp;
        }
      }
    }

    for (int x : table) {
      System.out.print(x + " ");
    }
    System.out.println();

    int[] tabNegative = new int[n];
    int[] tabPositive = new int[n];

    for (int x : table) {
      System.out.print(x + " ");
    }
    System.out.println();
  }

  // public static void main2(String[] args) {
  // int n = 0;
  // do {
  // if (n % 2 == 0) {
  // System.out.println(n + " est pair");
  // n += 3;
  // continue;
  // }

  // if (n % 3 == 0) {
  // System.out.println(n + " est multiple de 3");
  // n += 5;
  // }
  // if (n % 5 == 0) {
  // System.out.println(n + " est multiple de 5");
  // reak;
  // } while (true);
  // }
}


