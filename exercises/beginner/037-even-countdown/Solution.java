package exercises.beginner.p037_even_countdown;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static int[] solve(int n) {
    int start = (n % 2 == 0) ? n : n - 1;
    if (start < 2) return new int[0];

    List<Integer> list = new ArrayList<>();
    for (int i = start; i >= 2; i -= 2) {
      list.add(i);
    }

    int[] result = new int[list.size()];
    for (int i = 0; i < list.size(); i++) {
      result[i] = list.get(i);
    }
    return result;
  }
}
