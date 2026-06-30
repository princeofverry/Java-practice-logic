package exercises.beginner.p010_average_of_numbers;

public class Solution {
  public static double solve(double[] nums) {
    if (nums == null || nums.length == 0) return 0.0;
    double sum = 0.0;
    for (double val : nums) {
      sum += val;
    }
    return sum / nums.length;
  }
}
