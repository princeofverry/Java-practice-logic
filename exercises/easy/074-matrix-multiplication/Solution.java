package exercises.easy.p074_matrix_multiplication;

public class Solution {
  public static int[][] solve(int[][] a, int[][] b) {
    if (a == null || b == null || a.length == 0 || b.length == 0 || b[0].length == 0) {
      return new int[0][0];
    }
    int r1 = a.length;
    int c1 = a[0].length;
    int r2 = b.length;
    int c2 = b[0].length;

    if (c1 != r2) {
      return new int[0][0];
    }

    int[][] product = new int[r1][c2];
    for (int i = 0; i < r1; i++) {
      for (int j = 0; j < c2; j++) {
        for (int k = 0; k < c1; k++) {
          product[i][j] += a[i][k] * b[k][j];
        }
      }
    }
    return product;
  }
}
