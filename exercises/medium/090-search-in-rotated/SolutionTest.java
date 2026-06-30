package exercises.medium.p090_search_in_rotated;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testRotated() {
    assertThat(Solution.solve(new int[] {4, 5, 6, 7, 0, 1, 2}, 0)).isEqualTo(4);
    assertThat(Solution.solve(new int[] {4, 5, 6, 7, 0, 1, 2}, 3)).isEqualTo(-1);
  }
}
