package exercises.beginner.p011_iterative_factorial;

public class Solution {
  public static long solve(int n) {
    long result = 1;
    for (int i = 2; i <= n; i++) {
      result *= i;
    }
    return result;
  }
}
