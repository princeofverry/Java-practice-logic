package exercises.beginner.p016_convert_minutes;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMinutes() {
    assertThat(Solution.solve(130)).isEqualTo("2h 10m");
    assertThat(Solution.solve(45)).isEqualTo("0h 45m");
    assertThat(Solution.solve(-10)).isEqualTo("0h 0m");
  }
}
