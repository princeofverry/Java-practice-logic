package exercises.easy.p062_missing_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMissing() {
    assertThat(Solution.solve(new int[] {3, 0, 1})).isEqualTo(2);
    assertThat(Solution.solve(new int[] {9, 6, 4, 2, 3, 5, 7, 0, 1})).isEqualTo(8);
  }
}
