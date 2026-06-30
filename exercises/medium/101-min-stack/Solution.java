package exercises.medium.p101_min_stack;

public class Solution {
  public static int[] solve(String[] ops, int[] vals) {
    if (ops == null || vals == null) return new int[0];
    int n = ops.length;
    int[] data = new int[n];
    int[] minData = new int[n];
    int top = -1;
    int[] outputs = new int[n];

    for (int i = 0; i < n; i++) {
      String op = ops[i];
      int val = vals[i];
      if (op.equals("push")) {
        top++;
        data[top] = val;
        if (top == 0) {
          minData[top] = val;
        } else {
          minData[top] = Math.min(val, minData[top - 1]);
        }
        outputs[i] = 0;
      } else if (op.equals("pop")) {
        if (top == -1) {
          outputs[i] = -1;
        } else {
          outputs[i] = 0;
          top--;
        }
      } else if (op.equals("top")) {
        outputs[i] = (top == -1) ? -1 : data[top];
      } else if (op.equals("getMin")) {
        outputs[i] = (top == -1) ? -1 : minData[top];
      }
    }
    return outputs;
  }
}
