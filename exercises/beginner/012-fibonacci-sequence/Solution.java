package exercises.beginner.p012_fibonacci_sequence;

public class Solution {
  public static int[] solve(int n) {
    if (n <= 0) return new int[0];
    if (n == 1) return new int[] {0};

    int[] fib = new int[n];
    fib[0] = 0;
    fib[1] = 1;

    for (int i = 2; i < n; i++) {
      fib[i] = fib[i - 1] + fib[i - 2];
    }
    return fib;
  }
}
