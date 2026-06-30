package exercises.easy.p053_count_char_case_insensitive;

public class Solution {
  public static int solve(String s, char c) {
    if (s == null) return 0;
    char targetLower = Character.toLowerCase(c);
    int count = 0;
    for (int i = 0; i < s.length(); i++) {
      if (Character.toLowerCase(s.charAt(i)) == targetLower) {
        count++;
      }
    }
    return count;
  }
}
