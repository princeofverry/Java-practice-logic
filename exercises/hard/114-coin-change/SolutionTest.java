package exercises.hard.p114_coin_change;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCoins() {
    assertThat(Solution.solve(new int[] {1, 2, 5}, 11)).isEqualTo(3); // 5 + 5 + 1
    assertThat(Solution.solve(new int[] {2}, 3)).isEqualTo(-1);
  }
}
