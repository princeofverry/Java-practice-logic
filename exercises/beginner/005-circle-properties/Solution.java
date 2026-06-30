package exercises.beginner.p005_circle_properties;

public class Solution {
  public static double[] solve(double radius) {
    double area = Math.PI * radius * radius;
    double circumference = 2.0 * Math.PI * radius;
    return new double[] {area, circumference};
  }
}
