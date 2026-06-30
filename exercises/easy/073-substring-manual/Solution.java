package exercises.easy.p073_substring_manual;

public class Solution {
  public static int solve(String s, String sub) {
    if (s == null || sub == null) return -1;
    if (sub.isEmpty()) return 0;

    int n = s.length();
    int m = sub.length();
    for (int i = 0; i <= n - m; i++) {
      int j = 0;
      while (j < m && s.charAt(i + j) == sub.charAt(j)) {
        j++;
      }
      if (j == m) {
        return i;
      }
    }
    return -1;
  }
}
