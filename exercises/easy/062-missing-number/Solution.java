package exercises.easy.p062_missing_number;

public class Solution {
  public static int solve(int[] nums) {
    if (nums == null) return -1;
    int n = nums.length;
    long expectedSum = (long) n * (n + 1) / 2;
    long actualSum = 0;
    for (int x : nums) {
      actualSum += x;
    }
    return (int) (expectedSum - actualSum);
  }
}
