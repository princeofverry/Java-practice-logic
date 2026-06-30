package exercises.beginner.p009_simple_calculator;

public class Solution {
  public static double solve(double a, double b, char op) {
    return switch (op) {
      case '+' -> a + b;
      case '-' -> a - b;
      case '*' -> a * b;
      case '/' -> (b == 0.0) ? Double.NaN : a / b;
      default -> Double.NaN;
    };
  }
}
