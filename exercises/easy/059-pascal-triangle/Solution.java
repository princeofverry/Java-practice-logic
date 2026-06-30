package exercises.easy.p059_pascal_triangle;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static List<List<Integer>> solve(int numRows) {
    List<List<Integer>> triangle = new ArrayList<>();
    if (numRows <= 0) return triangle;

    for (int i = 0; i < numRows; i++) {
      List<Integer> row = new ArrayList<>();
      for (int j = 0; j <= i; j++) {
        if (j == 0 || j == i) {
          row.add(1);
        } else {
          int val = triangle.get(i - 1).get(j - 1) + triangle.get(i - 1).get(j);
          row.add(val);
        }
      }
      triangle.add(row);
    }
    return triangle;
  }
}
