package exercises.beginner.p019_swap_variables;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSwap() {
    assertThat(Solution.solve(5, 10)).containsExactly(10, 5);
    assertThat(Solution.solve(-3, 8)).containsExactly(8, -3);
  }
}
