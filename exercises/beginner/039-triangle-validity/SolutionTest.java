package exercises.beginner.p039_triangle_validity;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTriangle() {
    assertThat(Solution.solve(3.0, 4.0, 5.0)).isTrue();
    assertThat(Solution.solve(1.0, 2.0, 5.0)).isFalse();
  }
}
