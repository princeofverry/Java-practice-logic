package exercises.beginner.p027_merge_uppercase;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMerge() {
    assertThat(Solution.solve("hello", "world")).isEqualTo("HELLOWORLD");
    assertThat(Solution.solve("abc", null)).isEqualTo("ABC");
  }
}
