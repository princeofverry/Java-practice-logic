package exercises.medium.p091_implement_stack_array;

public class Solution {
  public static int[] solve(String[] ops, int[] vals) {
    if (ops == null || vals == null) return new int[0];
    int n = ops.length;
    int[] stack = new int[n];
    int top = -1;
    int[] outputs = new int[n];

    for (int i = 0; i < n; i++) {
      String op = ops[i];
      int val = vals[i];
      if (op.equals("push")) {
        stack[++top] = val;
        outputs[i] = 0;
      } else if (op.equals("pop")) {
        if (top == -1) {
          outputs[i] = -1;
        } else {
          outputs[i] = stack[top--];
        }
      } else if (op.equals("peek")) {
        if (top == -1) {
          outputs[i] = -1;
        } else {
          outputs[i] = stack[top];
        }
      }
    }
    return outputs;
  }
}
