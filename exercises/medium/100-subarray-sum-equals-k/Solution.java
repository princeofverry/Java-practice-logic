package exercises.medium.p100_subarray_sum_equals_k;

import java.util.HashMap;
import java.util.Map;

public class Solution {
  public static int solve(int[] nums, int k) {
    if (nums == null) return 0;
    int count = 0;
    int sum = 0;
    Map<Integer, Integer> map = new HashMap<>();
    map.put(0, 1); // seed for prefix sum == k

    for (int num : nums) {
      sum += num;
      if (map.containsKey(sum - k)) {
        count += map.get(sum - k);
      }
      map.put(sum, map.getOrDefault(sum, 0) + 1);
    }
    return count;
  }
}
