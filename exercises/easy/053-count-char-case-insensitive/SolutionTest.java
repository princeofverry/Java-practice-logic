package exercises.easy.p053_count_char_case_insensitive;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCount() {
    assertThat(Solution.solve("hello", 'L')).isEqualTo(2);
    assertThat(Solution.solve("abc", 'x')).isEqualTo(0);
    assertThat(Solution.solve(null, 'a')).isEqualTo(0);
  }
}
