package exercises.easy.p061_merge_sorted_arrays;

public class Solution {
  public static int[] solve(int[] a, int[] b) {
    if (a == null && b == null) return new int[0];
    if (a == null || a.length == 0) return b == null ? new int[0] : b.clone();
    if (b == null || b.length == 0) return a.clone();

    int[] merged = new int[a.length + b.length];
    int i = 0, j = 0, k = 0;
    while (i < a.length && j < b.length) {
      if (a[i] <= b[j]) {
        merged[k++] = a[i++];
      } else {
        merged[k++] = b[j++];
      }
    }
    while (i < a.length) {
      merged[k++] = a[i++];
    }
    while (j < b.length) {
      merged[k++] = b[j++];
    }
    return merged;
  }
}
