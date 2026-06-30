package exercises.medium.p097_find_all_duplicates;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  public static List<Integer> solve(int[] nums) {
    List<Integer> res = new ArrayList<>();
    if (nums == null) return res;
    for (int i = 0; i < nums.length; i++) {
      int val = Math.abs(nums[i]);
      int targetIdx = val - 1;
      if (nums[targetIdx] < 0) {
        res.add(val);
      } else {
        nums[targetIdx] = -nums[targetIdx];
      }
    }
    return res;
  }
}
