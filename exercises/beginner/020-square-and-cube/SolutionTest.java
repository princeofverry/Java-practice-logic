package exercises.beginner.p020_square_and_cube;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPower() {
    assertThat(Solution.solve(3)).containsExactly(9, 27);
    assertThat(Solution.solve(-2)).containsExactly(4, -8);
  }
}
