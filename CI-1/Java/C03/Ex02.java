package C03;

public class Ex02 {
    public static void main(String[] args) {
        String s = "32@!olleH 9dlroW, sihT si 23a tset!? 8";
        System.out.println(solve(s));
    }

    public static String solve(String s) {
        s = filterChars(s);
        s = reverseWordsChars(s);
        s = capitalizeFirstLetter(s);
        s += ".";
        return s;
    }

    public static String filterChars(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isLetter(c) || c == ' ') {
                sb.append(c);
            }
        }
        return sb.toString();
    }

    public static String reverseWordsChars(String s) {
        String[] words = s.split(" ");
        StringBuilder sb = new StringBuilder();
        for (String word : words) {
            sb.append(reverse(word)).append(" ");
        }
        return sb.toString().trim();
    }

    public static String reverse(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = s.length() - 1; i >= 0; i--) {
            sb.append(s.charAt(i));
        }
        return sb.toString();
    }

    public static String capitalizeFirstLetter(String s) {
        char[] chars = s.toCharArray();
        chars[0] = Character.toUpperCase(chars[0]);
        return new String(chars);
    }
}
