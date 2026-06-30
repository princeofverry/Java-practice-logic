package exercises.medium.p101_min_stack;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMinStack() {
    String[] ops = {"push", "push", "getMin", "pop", "getMin"};
    int[] vals = {5, 2, 0, 0, 0};
    assertThat(Solution.solve(ops, vals)).containsExactly(0, 0, 2, 0, 5);
  }
}
