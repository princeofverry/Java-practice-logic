package exercises.beginner.p006_temperature_conversion;

public class Main {
  public static void main(String[] args) {
    double[] res = Solution.solve(100.0);
    System.out.println("F: " + res[0] + ", R: " + res[1] + ", K: " + res[2]);
  }
}
