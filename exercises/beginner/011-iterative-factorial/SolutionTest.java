package exercises.beginner.p011_iterative_factorial;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testFactorial() {
    assertThat(Solution.solve(0)).isEqualTo(1L);
    assertThat(Solution.solve(1)).isEqualTo(1L);
    assertThat(Solution.solve(5)).isEqualTo(120L);
    assertThat(Solution.solve(20)).isEqualTo(2432902008176640000L);
  }
}
