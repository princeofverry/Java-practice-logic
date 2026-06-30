package exercises.beginner.p037_even_countdown;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCountdown() {
    assertThat(Solution.solve(8)).containsExactly(8, 6, 4, 2);
    assertThat(Solution.solve(9)).containsExactly(8, 6, 4, 2);
    assertThat(Solution.solve(1)).isEmpty();
  }
}
