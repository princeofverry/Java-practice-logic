package exercises.beginner.p005_circle_properties;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCircle() {
    double[] result = Solution.solve(3.0);
    assertThat(result[0]).isCloseTo(Math.PI * 9.0, Offset.offset(0.001));
    assertThat(result[1]).isCloseTo(2.0 * Math.PI * 3.0, Offset.offset(0.001));
  }
}
