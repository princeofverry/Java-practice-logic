package exercises.beginner.p027_merge_uppercase;

public class Solution {
  public static String solve(String a, String b) {
    String first = (a == null) ? "" : a;
    String second = (b == null) ? "" : b;
    return (first + second).toUpperCase();
  }
}
