package exercises.easy.p078_reverse_words;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testReverse() {
    assertThat(Solution.solve("the sky is blue")).isEqualTo("blue is sky the");
    assertThat(Solution.solve("  hello world  ")).isEqualTo("world hello");
    assertThat(Solution.solve(null)).isEqualTo("");
  }
}
