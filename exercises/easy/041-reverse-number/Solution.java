package exercises.easy.p041_reverse_number;

public class Solution {
  public static int solve(int n) {
    long reversed = 0;
    int temp = Math.abs(n);
    while (temp > 0) {
      reversed = reversed * 10 + (temp % 10);
      temp /= 10;
    }
    if (reversed > Integer.MAX_VALUE) {
      return 0;
    }
    return n < 0 ? (int) -reversed : (int) reversed;
  }
}
