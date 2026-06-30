package exercises.easy.p057_matrix_addition;

public class Solution {
  public static int[][] solve(int[][] a, int[][] b) {
    if (a == null || b == null || a.length == 0 || b.length == 0) {
      return new int[0][0];
    }
    int rows = a.length;
    int cols = a[0].length;
    if (b.length != rows || b[0].length != cols) {
      return new int[0][0];
    }
    int[][] sum = new int[rows][cols];
    for (int i = 0; i < rows; i++) {
      for (int j = 0; j < cols; j++) {
        sum[i][j] = a[i][j] + b[i][j];
      }
    }
    return sum;
  }
}
