package exercises.medium.p083_longest_substring_without_repeating;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLongest() {
    assertThat(Solution.solve("abcabcbb")).isEqualTo(3);
    assertThat(Solution.solve("bbbbb")).isEqualTo(1);
    assertThat(Solution.solve("pwwkew")).isEqualTo(3);
  }
}
