package exercises.easy.p070_remove_excess_spaces;

public class Solution {
  public static String solve(String s) {
    if (s == null) return null;
    return s.trim().replaceAll("\\s+", " ");
  }
}
