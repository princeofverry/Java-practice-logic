package exercises.easy.p065_title_case;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTitle() {
    assertThat(Solution.solve("hello world")).isEqualTo("Hello World");
    assertThat(Solution.solve("  leading spaces")).isEqualTo("  Leading Spaces");
    assertThat(Solution.solve(null)).isNull();
  }
}
