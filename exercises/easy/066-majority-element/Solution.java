package exercises.easy.p066_majority_element;

public class Solution {
  public static int solve(int[] nums) {
    int candidate = nums[0];
    int count = 0;
    for (int num : nums) {
      if (count == 0) {
        candidate = num;
      }
      count += (num == candidate) ? 1 : -1;
    }
    return candidate;
  }
}
