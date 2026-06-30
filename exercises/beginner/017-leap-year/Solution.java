package exercises.beginner.p017_leap_year;

public class Solution {
  public static boolean solve(int year) {
    if (year % 400 == 0) return true;
    if (year % 100 == 0) return false;
    return year % 4 == 0;
  }
}
