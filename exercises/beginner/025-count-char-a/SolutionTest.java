package exercises.beginner.p025_count_char_a;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCount() {
    assertThat(Solution.solve("Banana")).isEqualTo(3);
    assertThat(Solution.solve("xyz")).isEqualTo(0);
    assertThat(Solution.solve(null)).isEqualTo(0);
  }
}
