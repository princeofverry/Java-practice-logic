package exercises.medium.p085_move_zeroes;

public class Solution {
  public static int[] solve(int[] nums) {
    if (nums == null) return null;
    int insertPos = 0;
    for (int num : nums) {
      if (num != 0) {
        nums[insertPos++] = num;
      }
    }
    while (insertPos < nums.length) {
      nums[insertPos++] = 0;
    }
    return nums;
  }
}
