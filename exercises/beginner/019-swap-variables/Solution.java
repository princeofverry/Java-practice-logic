package exercises.beginner.p019_swap_variables;

public class Solution {
  public static int[] solve(int a, int b) {
    // Simple mathematical swapping simulation
    a = a + b;
    b = a - b;
    a = a - b;
    return new int[] {a, b}; // returns [original_b, original_a]
  }
}
