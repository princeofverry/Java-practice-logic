package exercises.easy.p074_matrix_multiplication;

public class Main {
  public static void main(String[] args) {
    int[][] res = Solution.solve(new int[][] {{1, 2}}, new int[][] {{3}, {4}});
    System.out.println("Result: " + res[0][0]);
  }
}
