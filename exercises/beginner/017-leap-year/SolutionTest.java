package exercises.beginner.p017_leap_year;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLeap() {
    assertThat(Solution.solve(2024)).isTrue();
    assertThat(Solution.solve(1900)).isFalse();
    assertThat(Solution.solve(2000)).isTrue();
    assertThat(Solution.solve(2023)).isFalse();
  }
}
