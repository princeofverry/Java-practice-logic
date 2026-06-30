package exercises.beginner.p025_count_char_a;

public class Solution {
  public static int solve(String s) {
    if (s == null || s.isEmpty()) return 0;
    int count = 0;
    for (int i = 0; i < s.length(); i++) {
      char c = s.charAt(i);
      if (c == 'a' || c == 'A') {
        count++;
      }
    }
    return count;
  }
}
