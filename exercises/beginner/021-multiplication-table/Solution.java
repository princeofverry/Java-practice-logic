package exercises.beginner.p021_multiplication_table;

public class Solution {
  public static int[] solve(int n) {
    int[] table = new int[10];
    for (int i = 0; i < 10; i++) {
      table[i] = n * (i + 1);
    }
    return table;
  }
}
