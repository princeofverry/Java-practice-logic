package exercises.beginner.p009_simple_calculator;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCalculator() {
    assertThat(Solution.solve(10.0, 5.0, '+')).isCloseTo(15.0, Offset.offset(0.001));
    assertThat(Solution.solve(10.0, 5.0, '/')).isCloseTo(2.0, Offset.offset(0.001));
    assertThat(Solution.solve(10.0, 0.0, '/')).isNaN();
  }
}
