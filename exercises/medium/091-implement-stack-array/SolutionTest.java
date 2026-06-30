package exercises.medium.p091_implement_stack_array;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testStack() {
    String[] ops = {"push", "push", "peek", "pop", "pop"};
    int[] vals = {5, 10, 0, 0, 0};
    assertThat(Solution.solve(ops, vals)).containsExactly(0, 0, 10, 10, 5);
  }
}
