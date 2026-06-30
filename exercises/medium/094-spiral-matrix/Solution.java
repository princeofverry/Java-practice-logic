package exercises.medium.p094_spiral_matrix;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static List<Integer> solve(int[][] matrix) {
    List<Integer> res = new ArrayList<>();
    if (matrix == null || matrix.length == 0 || matrix[0].length == 0) {
      return res;
    }

    int top = 0;
    int bottom = matrix.length - 1;
    int left = 0;
    int right = matrix[0].length - 1;

    while (left <= right && top <= bottom) {
      // Traverse Right
      for (int i = left; i <= right; i++) {
        res.add(matrix[top][i]);
      }
      top++;

      // Traverse Down
      for (int i = top; i <= bottom; i++) {
        res.add(matrix[i][right]);
      }
      right--;

      if (top <= bottom) {
        // Traverse Left
        for (int i = right; i >= left; i--) {
          res.add(matrix[bottom][i]);
        }
        bottom--;
      }

      if (left <= right) {
        // Traverse Up
        for (int i = bottom; i >= top; i--) {
          res.add(matrix[i][left]);
        }
        left++;
      }
    }
    return res;
  }
}
