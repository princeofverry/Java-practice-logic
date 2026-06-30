package exercises.beginner.p040_decimal_to_binary;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testBinary() {
    assertThat(Solution.solve(10)).isEqualTo("1010");
    assertThat(Solution.solve(0)).isEqualTo("0");
    assertThat(Solution.solve(1)).isEqualTo("1");
  }
}
