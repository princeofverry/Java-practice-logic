package exercises.beginner.p022_sum_of_odds;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSumOdds() {
    assertThat(Solution.solve(5)).isEqualTo(9); // 1 + 3 + 5
    assertThat(Solution.solve(6)).isEqualTo(9); // 1 + 3 + 5
    assertThat(Solution.solve(0)).isEqualTo(0);
  }
}
