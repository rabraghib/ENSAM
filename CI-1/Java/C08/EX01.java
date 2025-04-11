package C08;

import java.util.HashSet;
import java.util.Scanner;

public class EX01 {
    public static void main(String[] args) {
        HashSet<Integer> nums = new HashSet<Integer>();

        while(true) {
            Scanner sc = new Scanner(System.in);
            System.out.print("Entrer number : ");
            int number = sc.nextInt();
            if (nums.contains(number)) {
                System.out.println(number + " deja dans la liste");
            } else {
                nums.add(number);
            }
            if (number < 0) break;
        }

        System.out.println("Nums : ");
        for (Integer num : nums) {
            System.out.print(num + " ");
        }
    }
}
