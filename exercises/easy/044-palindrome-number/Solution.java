package exercises.easy.p044_palindrome_number;

public class Solution {
  public static boolean solve(int n) {
    if (n < 0) return false;
    if (n < 10) return true;

    int temp = n;
    int reversed = 0;
    while (temp > 0) {
      reversed = reversed * 10 + (temp % 10);
      temp /= 10;
    }
    return reversed == n;
  }
}
