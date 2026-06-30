package exercises.beginner.p028_word_count;

public class Solution {
  public static int solve(String s) {
    if (s == null || s.trim().isEmpty()) return 0;
    String[] tokens = s.trim().split("\\s+");
    return tokens.length;
  }
}
