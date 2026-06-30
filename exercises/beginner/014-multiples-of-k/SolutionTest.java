package exercises.beginner.p014_multiples_of_k;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMultiples() {
    assertThat(Solution.solve(1, 10, 3)).containsExactly(3, 6, 9);
    assertThat(Solution.solve(5, 5, 5)).containsExactly(5);
    assertThat(Solution.solve(10, 1, 2)).isEmpty();
  }
}
