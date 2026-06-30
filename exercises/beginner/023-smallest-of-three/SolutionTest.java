package exercises.beginner.p023_smallest_of_three;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSmallest() {
    assertThat(Solution.solve(5, 3, 9)).isEqualTo(3);
    assertThat(Solution.solve(-10, -5, -20)).isEqualTo(-20);
  }
}
