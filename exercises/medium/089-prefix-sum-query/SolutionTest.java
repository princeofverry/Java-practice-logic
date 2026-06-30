package exercises.medium.p089_prefix_sum_query;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPrefix() {
    int[] nums = {-2, 0, 3, -5, 2, -1};
    int[][] queries = {{0, 2}, {2, 5}, {0, 5}};
    assertThat(Solution.solve(nums, queries)).containsExactly(1, -1, -3);
  }
}
