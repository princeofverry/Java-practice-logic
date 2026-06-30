package exercises.beginner.p016_convert_minutes;

public class Solution {
  public static String solve(int minutes) {
    if (minutes < 0) return "0h 0m";
    int h = minutes / 60;
    int m = minutes % 60;
    return h + "h " + m + "m";
  }
}
