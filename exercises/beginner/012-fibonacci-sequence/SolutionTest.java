package exercises.beginner.p012_fibonacci_sequence;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testFibonacci() {
    assertThat(Solution.solve(0)).isEmpty();
    assertThat(Solution.solve(1)).containsExactly(0);
    assertThat(Solution.solve(5)).containsExactly(0, 1, 1, 2, 3);
  }
}
