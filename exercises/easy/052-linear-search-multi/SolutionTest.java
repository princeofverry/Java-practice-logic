package exercises.easy.p052_linear_search_multi;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSearch() {
    assertThat(Solution.solve(new int[] {1, 2, 3, 2, 4, 2}, 2)).containsExactly(1, 3, 5);
    assertThat(Solution.solve(new int[] {1, 2, 3}, 5)).isEmpty();
    assertThat(Solution.solve(null, 5)).isEmpty();
  }
}
