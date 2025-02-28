package C03;

public class Ex01 {
    public static void main(String[] args) {
        System.out.println("isPalindrome(radar): " + isPalindrome("radar"));
        System.out.println("isPalindrome(abc): " + isPalindrome("abc"));
        System.out.println("isPalindrome(abcba): " + isPalindrome("abcba"));

        System.out.println("numOccurances(abc, a): " + numOccurances("abc", 'a'));
        System.out.println("numOccurances(hello, l): " + numOccurances("hello", 'l'));

        System.out.println("reverseWords(Hello World): " + reverseWords("Hello World"));
        System.out.println("reverseWords(Aaaa Bbbb Cccc Dccc): " + reverseWords("Aaaa Bbbb Cccc Dccc"));
    }

    public static boolean isPalindrome(String s) {
        int n = s.length();
        for (int i = 0; i < n / 2; i++) {
            if (s.charAt(i) != s.charAt(n - 1 - i)) {
                return false;
            }
        }
        return true;
    }

    public static int numOccurances(String s, char ch) {
        int n = s.length();
        int count = 0;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == ch) {
                count++;
            }
        }
        return count;
    }

    public static String reverseWords(String s) {
        String[] words = s.split(" ");
        StringBuilder reversed = new StringBuilder();
        for (int i = words.length - 1; i >= 0; i--) {
            reversed.append(words[i]).append(" ");
        }
        return reversed.toString();
    }
}
