package exercises.medium.p083_longest_substring_without_repeating;

import java.util.HashMap;
import java.util.Map;

public class Solution {
  public static int solve(String s) {
    if (s == null || s.isEmpty()) return 0;
    int maxLen = 0;
    Map<Character, Integer> map = new HashMap<>();
    for (int left = 0, right = 0; right < s.length(); right++) {
      char rChar = s.charAt(right);
      if (map.containsKey(rChar)) {
        left = Math.max(left, map.get(rChar) + 1);
      }
      map.put(rChar, right);
      maxLen = Math.max(maxLen, right - left + 1);
    }
    return maxLen;
  }
}
