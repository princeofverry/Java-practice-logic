package exercises.beginner.p031_manual_power;

public class Solution {
  public static long solve(int base, int exp) {
    long result = 1;
    for (int i = 0; i < exp; i++) {
      result *= base;
    }
    return result;
  }
}
