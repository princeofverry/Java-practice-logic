package exercises.easy.p047_lcm;

public class Solution {
  private static int gcd(int a, int b) {
    while (b != 0) {
      int temp = b;
      b = a % b;
      a = temp;
    }
    return a;
  }

  public static int solve(int a, int b) {
    if (a == 0 || b == 0) return 0;
    // Avoid overflow in product before division
    long product = (long) a * b;
    return (int) (product / gcd(a, b));
  }
}
