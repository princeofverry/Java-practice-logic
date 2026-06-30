package exercises.medium.p105_permutations;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  private static void backtrack(List<List<Integer>> list, List<Integer> tempList, int[] nums) {
    if (tempList.size() == nums.length) {
      list.add(new ArrayList<>(tempList));
    } else {
      for (int i = 0; i < nums.length; i++) {
        if (tempList.contains(nums[i])) continue; // element already exists, skip
        tempList.add(nums[i]);
        backtrack(list, tempList, nums);
        tempList.remove(tempList.size() - 1);
      }
    }
  }

  public static List<List<Integer>> solve(int[] nums) {
    List<List<Integer>> list = new ArrayList<>();
    if (nums == null) return list;
    backtrack(list, new ArrayList<>(), nums);
    return list;
  }
}
