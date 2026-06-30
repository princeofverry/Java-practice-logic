package exercises.beginner.p030_gpa_conversion;

public class Solution {
  public static double solve(char grade) {
    return switch (Character.toUpperCase(grade)) {
      case 'A' -> 4.0;
      case 'B' -> 3.0;
      case 'C' -> 2.0;
      case 'D' -> 1.0;
      case 'F' -> 0.0;
      default -> -1.0;
    };
  }
}
