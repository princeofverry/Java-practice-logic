package exercises.easy.p075_closest_to_average;

public class Solution {
  public static int solve(int[] arr) {
    if (arr == null || arr.length == 0) return 0;
    double sum = 0;
    for (int x : arr) sum += x;
    double avg = sum / arr.length;

    int closest = arr[0];
    double minDiff = Math.abs(arr[0] - avg);
    for (int i = 1; i < arr.length; i++) {
      double diff = Math.abs(arr[i] - avg);
      if (diff < minDiff) {
        minDiff = diff;
        closest = arr[i];
      }
    }
    return closest;
  }
}
