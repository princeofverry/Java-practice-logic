package exercises.beginner.p013_prime_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPrime() {
    assertThat(Solution.solve(2)).isTrue();
    assertThat(Solution.solve(4)).isFalse();
    assertThat(Solution.solve(17)).isTrue();
    assertThat(Solution.solve(1)).isFalse();
    assertThat(Solution.solve(-7)).isFalse();
  }
}
