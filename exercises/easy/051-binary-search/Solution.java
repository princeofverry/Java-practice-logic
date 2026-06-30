package exercises.easy.p051_binary_search;

public class Solution {
  public static int solve(int[] arr, int target) {
    if (arr == null) return -1;
    int low = 0, high = arr.length - 1;
    while (low <= high) {
      int mid = low + (high - low) / 2;
      if (arr[mid] == target) {
        return mid;
      } else if (arr[mid] < target) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return -1;
  }
}
