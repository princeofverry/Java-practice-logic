package exercises.medium.p085_move_zeroes;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMove() {
    int[] nums = new int[] {0, 1, 0, 3, 12};
    Solution.solve(nums);
    assertThat(nums).containsExactly(1, 3, 12, 0, 0);
  }
}
