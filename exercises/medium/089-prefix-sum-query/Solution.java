package exercises.medium.p089_prefix_sum_query;

public class Solution {
  public static int[] solve(int[] nums, int[][] queries) {
    if (nums == null || queries == null) return new int[0];
    int n = nums.length;
    long[] prefix = new long[n + 1];
    for (int i = 0; i < n; i++) {
      prefix[i + 1] = prefix[i] + nums[i];
    }

    int[] answers = new int[queries.length];
    for (int i = 0; i < queries.length; i++) {
      int left = queries[i][0];
      int right = queries[i][1];
      if (left < 0 || right >= n || left > right) {
        answers[i] = 0;
      } else {
        answers[i] = (int) (prefix[right + 1] - prefix[left]);
      }
    }
    return answers;
  }
}
