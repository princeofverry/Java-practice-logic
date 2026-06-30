package exercises.medium.p103_rotate_image;

public class Solution {
  public static int[][] solve(int[][] matrix) {
    if (matrix == null || matrix.length == 0) return matrix;
    int n = matrix.length;

    // 1. Transpose in-place
    for (int i = 0; i < n; i++) {
      for (int j = i; j < n; j++) {
        int temp = matrix[i][j];
        matrix[i][j] = matrix[j][i];
        matrix[j][i] = temp;
      }
    }

    // 2. Reverse each row
    for (int i = 0; i < n; i++) {
      int left = 0, right = n - 1;
      while (left < right) {
        int temp = matrix[i][left];
        matrix[i][left] = matrix[i][right];
        matrix[i][right] = temp;
        left++;
        right--;
      }
    }
    return matrix;
  }
}
