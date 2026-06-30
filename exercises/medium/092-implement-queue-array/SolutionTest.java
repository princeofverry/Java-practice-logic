package exercises.medium.p092_implement_queue_array;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testQueue() {
    String[] ops = {"enqueue", "enqueue", "peek", "dequeue", "dequeue"};
    int[] vals = {5, 10, 0, 0, 0};
    assertThat(Solution.solve(ops, vals)).containsExactly(0, 0, 5, 5, 10);
  }
}
