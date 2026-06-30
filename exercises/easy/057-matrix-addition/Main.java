package exercises.easy.p057_matrix_addition;

public class Main {
  public static void main(String[] args) {
    int[][] res = Solution.solve(new int[][] {{1}}, new int[][] {{2}});
    System.out.println("Result: " + res[0][0]);
  }
}
