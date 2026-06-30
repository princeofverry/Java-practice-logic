package exercises.easy.p049_selection_sort;

public class Solution {
  public static int[] solve(int[] arr) {
    if (arr == null) return null;
    int n = arr.length;
    for (int i = 0; i < n - 1; i++) {
      int minIdx = i;
      for (int j = i + 1; j < n; j++) {
        if (arr[j] < arr[minIdx]) {
          minIdx = j;
        }
      }
      int temp = arr[minIdx];
      arr[minIdx] = arr[i];
      arr[i] = temp;
    }
    return arr;
  }
}
