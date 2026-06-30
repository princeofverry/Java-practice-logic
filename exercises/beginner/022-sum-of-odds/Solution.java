package exercises.beginner.p022_sum_of_odds;

public class Solution {
  public static int solve(int n) {
    if (n < 1) return 0;
    int sum = 0;
    for (int i = 1; i <= n; i += 2) {
      sum += i;
    }
    return sum;
  }
}
