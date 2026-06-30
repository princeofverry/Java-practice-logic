package exercises.easy.p048_bubble_sort;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSort() {
    assertThat(Solution.solve(new int[] {5, 1, 4, 2, 8})).containsExactly(1, 2, 4, 5, 8);
    assertThat(Solution.solve(new int[] {})).isEmpty();
    assertThat(Solution.solve(null)).isNull();
  }
}
