package exercises.medium.p088_sliding_window_maximum;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMax() {
    assertThat(Solution.solve(new int[] {1, 3, -1, -3, 5, 3, 6, 7}, 3))
        .containsExactly(3, 3, 5, 5, 6, 7);
  }
}
