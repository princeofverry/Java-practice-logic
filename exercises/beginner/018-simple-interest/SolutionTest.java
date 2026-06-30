package exercises.beginner.p018_simple_interest;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testInterest() {
    assertThat(Solution.solve(1000.0, 5.0, 2.0)).isCloseTo(100.0, Offset.offset(0.001));
  }
}
