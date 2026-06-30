package exercises.medium.p086_product_except_self;

public class Solution {
  public static int[] solve(int[] nums) {
    if (nums == null) return new int[0];
    int n = nums.length;
    int[] result = new int[n];

    result[0] = 1;
    for (int i = 1; i < n; i++) {
      result[i] = result[i - 1] * nums[i - 1];
    }

    int right = 1;
    for (int i = n - 1; i >= 0; i--) {
      result[i] = result[i] * right;
      right *= nums[i];
    }
    return result;
  }
}
