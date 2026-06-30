package exercises.easy.p055_remove_duplicates_inplace;

public class Solution {
  public static int solve(int[] arr) {
    if (arr == null || arr.length == 0) return 0;
    int writeIdx = 1;
    for (int readIdx = 1; readIdx < arr.length; readIdx++) {
      if (arr[readIdx] != arr[readIdx - 1]) {
        arr[writeIdx] = arr[readIdx];
        writeIdx++;
      }
    }
    return writeIdx;
  }
}
