package exercises.easy.p079_perfect_number;

public class Solution {
  public static boolean solve(int n) {
    if (n <= 5) return false;
    long sum = 1; // 1 is always a divisor
    for (int i = 2; i * i <= n; i++) {
      if (n % i == 0) {
        sum += i;
        if (i * i != n) {
          sum += n / i;
        }
      }
    }
    return sum == n;
  }
}
