package exercises.easy.p051_binary_search;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSearch() {
    assertThat(Solution.solve(new int[] {2, 5, 8, 12, 16, 23, 38, 56, 72, 91}, 23)).isEqualTo(5);
    assertThat(Solution.solve(new int[] {2, 5, 8, 12, 16, 23, 38, 56, 72, 91}, 10)).isEqualTo(-1);
    assertThat(Solution.solve(null, 5)).isEqualTo(-1);
  }
}
