package exercises.beginner.p015_sum_of_digits;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSumDigits() {
    assertThat(Solution.solve(123)).isEqualTo(6);
    assertThat(Solution.solve(0)).isEqualTo(0);
    assertThat(Solution.solve(-45)).isEqualTo(9);
  }
}
