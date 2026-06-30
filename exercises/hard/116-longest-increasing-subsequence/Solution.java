package exercises.hard.p116_longest_increasing_subsequence;

public class Solution {
  public static int solve(int[] nums) {
    if (nums == null || nums.length == 0) return 0;
    int[] tails = new int[nums.length];
    int size = 0;
    for (int x : nums) {
      int i = 0, j = size;
      while (i != j) {
        int mid = (i + j) / 2;
        if (tails[mid] < x) {
          i = mid + 1;
        } else {
          j = mid;
        }
      }
      tails[i] = x;
      if (i == size) size++;
    }
    return size;
  }
}
