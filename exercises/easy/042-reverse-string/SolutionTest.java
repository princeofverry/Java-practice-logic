package exercises.easy.p042_reverse_string;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testReverse() {
    assertThat(Solution.solve("hello")).isEqualTo("olleh");
    assertThat(Solution.solve("a")).isEqualTo("a");
    assertThat(Solution.solve("")).isEqualTo("");
    assertThat(Solution.solve(null)).isNull();
  }
}
