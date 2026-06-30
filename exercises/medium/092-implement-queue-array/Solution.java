package exercises.medium.p092_implement_queue_array;

public class Solution {
  public static int[] solve(String[] ops, int[] vals) {
    if (ops == null || vals == null) return new int[0];
    int n = ops.length;
    int[] queue = new int[n];
    int head = 0, tail = 0, size = 0;
    int[] outputs = new int[n];

    for (int i = 0; i < n; i++) {
      String op = ops[i];
      int val = vals[i];
      if (op.equals("enqueue")) {
        queue[tail] = val;
        tail = (tail + 1) % n;
        size++;
        outputs[i] = 0;
      } else if (op.equals("dequeue")) {
        if (size == 0) {
          outputs[i] = -1;
        } else {
          outputs[i] = queue[head];
          head = (head + 1) % n;
          size--;
        }
      } else if (op.equals("peek")) {
        if (size == 0) {
          outputs[i] = -1;
        } else {
          outputs[i] = queue[head];
        }
      }
    }
    return outputs;
  }
}
