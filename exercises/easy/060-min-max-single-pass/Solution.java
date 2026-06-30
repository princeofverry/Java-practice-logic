package exercises.easy.p060_min_max_single_pass;

public class Solution {
  public static int[] solve(int[] arr) {
    if (arr == null || arr.length == 0) return new int[0];
    int min = arr[0];
    int max = arr[0];
    for (int i = 1; i < arr.length; i++) {
      if (arr[i] < min) {
        min = arr[i];
      }
      if (arr[i] > max) {
        max = arr[i];
      }
    }
    return new int[] {min, max};
  }
}
