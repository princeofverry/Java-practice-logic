package exercises.easy.p073_substring_manual;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSubstring() {
    assertThat(Solution.solve("hello", "ell")).isEqualTo(1);
    assertThat(Solution.solve("hello", "world")).isEqualTo(-1);
    assertThat(Solution.solve("hello", "")).isEqualTo(0);
    assertThat(Solution.solve(null, "ell")).isEqualTo(-1);
  }
}
