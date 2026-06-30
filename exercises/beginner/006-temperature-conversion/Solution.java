package exercises.beginner.p006_temperature_conversion;

public class Solution {
  public static double[] solve(double celsius) {
    double f = (celsius * 9.0 / 5.0) + 32.0;
    double r = celsius * 4.0 / 5.0;
    double k = celsius + 273.15;
    return new double[] {f, r, k};
  }
}
