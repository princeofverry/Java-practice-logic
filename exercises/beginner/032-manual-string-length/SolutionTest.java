package exercises.beginner.p032_manual_string_length;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLength() {
    assertThat(Solution.solve("hello")).isEqualTo(5);
    assertThat(Solution.solve(null)).isEqualTo(0);
  }
}
