package exercises.easy.p067_is_array_sorted;

public class Solution {
  public static boolean solve(int[] arr) {
    if (arr == null) return false;
    for (int i = 1; i < arr.length; i++) {
      if (arr[i] < arr[i - 1]) {
        return false;
      }
    }
    return true;
  }
}
