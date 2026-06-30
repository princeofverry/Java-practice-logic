package exercises.beginner.p031_manual_power;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPower() {
    assertThat(Solution.solve(2, 3)).isEqualTo(8L);
    assertThat(Solution.solve(5, 0)).isEqualTo(1L);
    assertThat(Solution.solve(-3, 3)).isEqualTo(-27L);
  }
}
