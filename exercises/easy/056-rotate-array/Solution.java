package exercises.easy.p056_rotate_array;

public class Solution {
  private static void reverse(int[] arr, int start, int end) {
    while (start < end) {
      int temp = arr[start];
      arr[start] = arr[end];
      arr[end] = temp;
      start++;
      end--;
    }
  }

  public static int[] solve(int[] arr, int k) {
    if (arr == null || arr.length == 0) return arr;
    int n = arr.length;
    k = k % n;
    if (k == 0) return arr;

    reverse(arr, 0, n - 1);
    reverse(arr, 0, k - 1);
    reverse(arr, k, n - 1);
    return arr;
  }
}
