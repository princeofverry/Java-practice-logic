package exercises.beginner.p035_absolute_value;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testAbs() {
    assertThat(Solution.solve(-5)).isEqualTo(5);
    assertThat(Solution.solve(10)).isEqualTo(10);
    assertThat(Solution.solve(0)).isEqualTo(0);
  }
}
