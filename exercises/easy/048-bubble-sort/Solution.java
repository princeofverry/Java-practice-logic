package exercises.easy.p048_bubble_sort;

public class Solution {
  public static int[] solve(int[] arr) {
    if (arr == null) return null;
    int n = arr.length;
    boolean swapped;
    for (int i = 0; i < n - 1; i++) {
      swapped = false;
      for (int j = 0; j < n - i - 1; j++) {
        if (arr[j] > arr[j + 1]) {
          int temp = arr[j];
          arr[j] = arr[j + 1];
          arr[j + 1] = temp;
          swapped = true;
        }
      }
      if (!swapped) break; // Array is sorted early
    }
    return arr;
  }
}
