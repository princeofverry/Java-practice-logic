package exercises.beginner.p040_decimal_to_binary;

public class Solution {
  public static String solve(int n) {
    if (n == 0) return "0";
    StringBuilder sb = new StringBuilder();
    int temp = n;
    while (temp > 0) {
      sb.append(temp % 2);
      temp /= 2;
    }
    return sb.reverse().toString();
  }
}
