package exercises.beginner.p010_average_of_numbers;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testAverage() {
    assertThat(Solution.solve(new double[] {1.0, 2.0, 3.0, 4.0}))
        .isCloseTo(2.5, Offset.offset(0.001));
    assertThat(Solution.solve(new double[] {})).isCloseTo(0.0, Offset.offset(0.001));
    assertThat(Solution.solve(null)).isCloseTo(0.0, Offset.offset(0.001));
  }
}
