package exercises.beginner.p028_word_count;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testWords() {
    assertThat(Solution.solve("Hello World")).isEqualTo(2);
    assertThat(Solution.solve("   Too   many   spaces   ")).isEqualTo(3);
    assertThat(Solution.solve(null)).isEqualTo(0);
  }
}
