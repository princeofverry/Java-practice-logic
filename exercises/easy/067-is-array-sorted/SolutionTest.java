package exercises.easy.p067_is_array_sorted;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSorted() {
    assertThat(Solution.solve(new int[] {1, 2, 3, 4})).isTrue();
    assertThat(Solution.solve(new int[] {1, 3, 2, 4})).isFalse();
    assertThat(Solution.solve(new int[] {})).isTrue();
    assertThat(Solution.solve(null)).isFalse();
  }
}
