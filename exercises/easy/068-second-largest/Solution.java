package exercises.easy.p068_second_largest;

public class Solution {
  public static int solve(int[] arr) {
    if (arr == null || arr.length < 2) return Integer.MIN_VALUE;
    int largest = Integer.MIN_VALUE;
    int second = Integer.MIN_VALUE;
    for (int val : arr) {
      if (val > largest) {
        second = largest;
        largest = val;
      } else if (val > second && val != largest) {
        second = val;
      }
    }
    return second;
  }
}
