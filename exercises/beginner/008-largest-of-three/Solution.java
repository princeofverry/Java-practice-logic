package exercises.beginner.p008_largest_of_three;

public class Solution {
  public static int solve(int a, int b, int c) {
    return Math.max(a, Math.max(b, c));
  }
}
