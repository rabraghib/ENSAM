import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.PriorityQueue;
import java.util.Queue;
import java.util.Random;
import java.util.Scanner;
import java.util.SortedMap;

import javax.print.attribute.standard.QueuedJobCount;

public class Tests {

  public static void main(String[] args) {

    int n = 20;
    int[] arr = new int[n];

    StringBuilder s = new StringBuilder();

    for (int i = 0; i < arr.length; i++) {
      final Random random = new Random();
      arr[i] = random.nextInt(41) - 20;
    }

    ArrayList<Integer> arr2 = new ArrayList<Integer>();
    for (int x : arr) {
      if (arr2.contains(x))
        continue;
      arr2.add(x);
    }

    System.out.printf("L1 = %d, L2 = %d\n", arr.length, arr2.size());

    print(arr2);

    ArrayList<String> noms = new ArrayList<>(List.of("A", "B", "C"));
    noms.forEach(nom -> System.out.println(nom.toUpperCase()));

    String str1 = new String("BOB");
    String str2 = "BOB";
    System.out.println(str1.equals(str2));
    System.out.println(str1 == str2);

    ArrayList<Integer> list = new ArrayList<>();

    for (int i = 0; i < 10; i++) {
      list.add(i);
    }

    int x = 5;
    System.out.println();
    System.out.println();
    System.out.println();
    System.out.println();

    int tab[] = new int[2];
    tab[0] = 1;
    tab[1] = 2;
    System.out.print(tab);

    Integer tab2[] = new Integer[2];
  }

  class Test1Exception extends Exception {
  }

  abstract class Test2Exception extends RuntimeException {
    // Test2Exception() {
    // super("dsds");

    // }

  }

  class Test1 {
    Test1(int x) {
    }
  }

  class Test2 extends Test1 {
    Test2(int x) {
      super(x);
    }

    static void print(ArrayList<Integer> r) {
      for (int x : r) {
        System.out.printf("%d\t", x);
      }

      ArrayList s = new ArrayList();
      System.out.println("");
    }

    void print2(ArrayList<Integer> r) {
      Test2.print(r);
    }
  }

  static void print(ArrayList<Integer> r) {
    for (int x : r) {
      System.out.printf("%d\t", x);
    }

    ArrayList s = new ArrayList();
    System.out.println("");
  }

}

interface X {
  default int x() {
    return 1;
  }
}

class InnerTests implements X {
  @Override
  public int x() {
    return 2;
  }
}
