package exercises.beginner.p039_triangle_validity;

public class Solution {
  public static boolean solve(double a, double b, double c) {
    return (a + b > c) && (a + c > b) && (b + c > a);
  }
}
