package exercises.easy.p049_selection_sort;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSort() {
    assertThat(Solution.solve(new int[] {64, 25, 12, 22, 11})).containsExactly(11, 12, 22, 25, 64);
  }
}
