package exercises.beginner.p001_even_odd;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testEvenOdd() {
    assertThat(Solution.solve(4)).isEqualTo("Even");
    assertThat(Solution.solve(7)).isEqualTo("Odd");
    assertThat(Solution.solve(0)).isEqualTo("Even");
    assertThat(Solution.solve(-3)).isEqualTo("Odd");
    assertThat(Solution.solve(-100)).isEqualTo("Even");
  }
}
