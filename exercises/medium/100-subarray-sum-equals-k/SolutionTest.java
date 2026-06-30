package exercises.medium.p100_subarray_sum_equals_k;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSubarray() {
    assertThat(Solution.solve(new int[] {1, 1, 1}, 2)).isEqualTo(2);
    assertThat(Solution.solve(new int[] {1, 2, 3}, 3)).isEqualTo(2);
  }
}
