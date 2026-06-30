package exercises.beginner.p036_convert_days;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testConvertDays() {
    assertThat(Solution.solve(400)).containsExactly(1, 1, 5); // 365 + 30 + 5
    assertThat(Solution.solve(0)).containsExactly(0, 0, 0);
  }
}
