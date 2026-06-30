package exercises.beginner.p026_first_occurrence;

public class Solution {
  public static int solve(String s, char c) {
    if (s == null) return -1;
    return s.indexOf(c);
  }
}
