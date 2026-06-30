package exercises.easy.p078_reverse_words;

public class Solution {
  public static String solve(String s) {
    if (s == null || s.trim().isEmpty()) return "";
    String[] words = s.trim().split("\\s+");
    StringBuilder sb = new StringBuilder();
    for (int i = words.length - 1; i >= 0; i--) {
      sb.append(words[i]);
      if (i > 0) sb.append(" ");
    }
    return sb.toString();
  }
}
