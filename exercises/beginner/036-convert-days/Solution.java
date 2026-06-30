package exercises.beginner.p036_convert_days;

public class Solution {
  public static int[] solve(int totalDays) {
    int years = totalDays / 365;
    int remainingDays = totalDays % 365;
    int months = remainingDays / 30;
    int days = remainingDays % 30;
    return new int[] {years, months, days};
  }
}
