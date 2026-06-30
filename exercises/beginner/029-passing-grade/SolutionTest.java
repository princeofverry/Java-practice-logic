package exercises.beginner.p029_passing_grade;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPass() {
    assertThat(Solution.solve(75.0, 85.0)).isTrue();
    assertThat(Solution.solve(69.0, 90.0)).isFalse();
    assertThat(Solution.solve(80.0, 75.0)).isFalse();
  }
}
