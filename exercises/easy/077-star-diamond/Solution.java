package exercises.easy.p077_star_diamond;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static List<String> solve(int n) {
    List<String> result = new ArrayList<>();
    if (n <= 0) return result;

    // Top and center
    for (int i = 0; i < n; i++) {
      StringBuilder sb = new StringBuilder();
      sb.append(" ".repeat(n - i - 1));
      sb.append("*".repeat(2 * i + 1));
      result.add(sb.toString());
    }

    // Bottom
    for (int i = n - 2; i >= 0; i--) {
      StringBuilder sb = new StringBuilder();
      sb.append(" ".repeat(n - i - 1));
      sb.append("*".repeat(2 * i + 1));
      result.add(sb.toString());
    }
    return result;
  }
}
