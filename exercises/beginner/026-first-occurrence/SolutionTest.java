package exercises.beginner.p026_first_occurrence;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testIndexOf() {
    assertThat(Solution.solve("hello", 'e')).isEqualTo(1);
    assertThat(Solution.solve("hello", 'z')).isEqualTo(-1);
    assertThat(Solution.solve(null, 'a')).isEqualTo(-1);
  }
}
