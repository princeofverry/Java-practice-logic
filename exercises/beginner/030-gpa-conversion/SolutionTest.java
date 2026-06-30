package exercises.beginner.p030_gpa_conversion;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testGpa() {
    assertThat(Solution.solve('a')).isCloseTo(4.0, Offset.offset(0.001));
    assertThat(Solution.solve('F')).isCloseTo(0.0, Offset.offset(0.001));
    assertThat(Solution.solve('X')).isCloseTo(-1.0, Offset.offset(0.001));
  }
}
