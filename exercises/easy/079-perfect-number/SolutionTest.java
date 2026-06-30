package exercises.easy.p079_perfect_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPerfect() {
    assertThat(Solution.solve(6)).isTrue(); // 1 + 2 + 3 = 6
    assertThat(Solution.solve(28)).isTrue(); // 1 + 2 + 4 + 7 + 14 = 28
    assertThat(Solution.solve(12)).isFalse();
  }
}
