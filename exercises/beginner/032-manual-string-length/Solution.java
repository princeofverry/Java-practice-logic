package exercises.beginner.p032_manual_string_length;

public class Solution {
  public static int solve(String s) {
    if (s == null) return 0;
    char[] arr = s.toCharArray();
    return arr.length; // array length property is allowed
  }
}
