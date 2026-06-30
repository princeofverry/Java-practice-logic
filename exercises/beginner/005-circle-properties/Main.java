package exercises.beginner.p005_circle_properties;

public class Main {
  public static void main(String[] args) {
    double[] properties = Solution.solve(3.0);
    System.out.println("Area: " + properties[0] + ", Circumference: " + properties[1]);
  }
}
