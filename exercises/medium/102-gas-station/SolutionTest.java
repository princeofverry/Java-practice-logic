package exercises.medium.p102_gas_station;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testGas() {
    int[] gas = {1, 2, 3, 4, 5};
    int[] cost = {3, 4, 5, 1, 2};
    assertThat(Solution.solve(gas, cost)).isEqualTo(3);
  }
}
