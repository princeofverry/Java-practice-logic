package exercises.beginner.p008_largest_of_three;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLargest() {
    assertThat(Solution.solve(3, 7, 2)).isEqualTo(7);
    assertThat(Solution.solve(-10, -5, -20)).isEqualTo(-5);
    assertThat(Solution.solve(100, 100, 50)).isEqualTo(100);
  }
}
