package exercises.easy.p066_majority_element;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMajority() {
    assertThat(Solution.solve(new int[] {3, 2, 3})).isEqualTo(3);
    assertThat(Solution.solve(new int[] {2, 2, 1, 1, 1, 2, 2})).isEqualTo(2);
  }
}
