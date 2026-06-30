package exercises.easy.p045_armstrong_number;

public class Solution {
  public static boolean solve(int n) {
    if (n < 0) return false;

    int temp = n;
    int digits = 0;
    while (temp > 0) {
      digits++;
      temp /= 10;
    }

    temp = n;
    long sum = 0;
    while (temp > 0) {
      int digit = temp % 10;
      sum += Math.pow(digit, digits);
      temp /= 10;
    }

    return sum == n;
  }
}
