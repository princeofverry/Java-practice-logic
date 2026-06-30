package exercises.medium.p098_longest_palindromic_substring;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLongest() {
    assertThat(Solution.solve("babad")).isIn("bab", "aba");
    assertThat(Solution.solve("cbbd")).isEqualTo("bb");
  }
}
