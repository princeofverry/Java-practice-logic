package exercises.easy.p076_star_pyramid;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static List<String> solve(int height) {
    List<String> result = new ArrayList<>();
    if (height <= 0) return result;
    for (int i = 0; i < height; i++) {
      StringBuilder sb = new StringBuilder();
      sb.append(" ".repeat(height - i - 1));
      sb.append("*".repeat(2 * i + 1));
      result.add(sb.toString());
    }
    return result;
  }
}
