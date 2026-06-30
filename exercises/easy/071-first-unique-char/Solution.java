package exercises.easy.p071_first_unique_char;

public class Solution {
  public static int solve(String s) {
    if (s == null) return -1;
    int[] counts = new int[256];
    for (int i = 0; i < s.length(); i++) {
      counts[s.charAt(i)]++;
    }
    for (int i = 0; i < s.length(); i++) {
      if (counts[s.charAt(i)] == 1) {
        return i;
      }
    }
    return -1;
  }
}
