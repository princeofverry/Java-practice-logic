package exercises.easy.p069_buy_sell_stock;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testProfit() {
    assertThat(Solution.solve(new int[] {7, 1, 5, 3, 6, 4})).isEqualTo(5); // Buy at 1, Sell at 6
    assertThat(Solution.solve(new int[] {7, 6, 4, 3, 1})).isEqualTo(0);
  }
}
