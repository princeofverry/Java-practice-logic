package exercises.beginner.p006_temperature_conversion;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testConversion() {
    double[] result = Solution.solve(100.0);
    assertThat(result[0]).isCloseTo(212.0, Offset.offset(0.001));
    assertThat(result[1]).isCloseTo(80.0, Offset.offset(0.001));
    assertThat(result[2]).isCloseTo(373.15, Offset.offset(0.001));
  }
}
