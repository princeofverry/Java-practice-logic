package exercises.beginner.p007_positive_negative_zero;

public class Solution {
  public static String solve(int n) {
    if (n > 0) return "Positive";
    if (n < 0) return "Negative";
    return "Zero";
  }
}
