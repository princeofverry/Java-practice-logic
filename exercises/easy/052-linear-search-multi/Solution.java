package exercises.easy.p052_linear_search_multi;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static int[] solve(int[] arr, int target) {
    if (arr == null) return new int[0];
    List<Integer> indices = new ArrayList<>();
    for (int i = 0; i < arr.length; i++) {
      if (arr[i] == target) {
        indices.add(i);
      }
    }
    int[] result = new int[indices.size()];
    for (int i = 0; i < indices.size(); i++) {
      result[i] = indices.get(i);
    }
    return result;
  }
}
