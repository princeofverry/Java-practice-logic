package exercises.beginner.p015_sum_of_digits;

public class Solution {
  public static int solve(int n) {
    long num = Math.abs((long) n);
    int sum = 0;
    while (num > 0) {
      sum += num % 10;
      num /= 10;
    }
    return sum;
  }
}
