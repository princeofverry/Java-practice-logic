package exercises.hard.p115_knapsack_01;

public class Solution {
  public static int solve(int[] weights, int[] values, int capacity) {
    if (weights == null || values == null || weights.length == 0 || capacity <= 0) return 0;
    int n = weights.length;
    int[] dp = new int[capacity + 1];

    for (int i = 0; i < n; i++) {
      for (int w = capacity; w >= weights[i]; w--) {
        dp[w] = Math.max(dp[w], dp[w - weights[i]] + values[i]);
      }
    }
    return dp[capacity];
  }
}
