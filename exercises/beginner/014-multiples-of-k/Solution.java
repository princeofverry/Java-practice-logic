package exercises.beginner.p014_multiples_of_k;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static int[] solve(int start, int end, int k) {
    if (start > end || k == 0) return new int[0];

    List<Integer> list = new ArrayList<>();
    for (int i = start; i <= end; i++) {
      if (i % k == 0) {
        list.add(i);
      }
    }

    int[] result = new int[list.size()];
    for (int i = 0; i < list.size(); i++) {
      result[i] = list.get(i);
    }
    return result;
  }
}
