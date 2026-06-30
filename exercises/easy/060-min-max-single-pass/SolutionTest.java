package exercises.easy.p060_min_max_single_pass;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMinMax() {
    assertThat(Solution.solve(new int[] {3, 1, 9, 2, 8})).containsExactly(1, 9);
    assertThat(Solution.solve(null)).isEmpty();
  }
}
