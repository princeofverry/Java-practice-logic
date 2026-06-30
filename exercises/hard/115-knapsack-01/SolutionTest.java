package exercises.hard.p115_knapsack_01;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testKnapsack() {
    int[] weights = {1, 2, 3};
    int[] values = {10, 15, 40};
    assertThat(Solution.solve(weights, values, 6)).isEqualTo(65);
  }
}
