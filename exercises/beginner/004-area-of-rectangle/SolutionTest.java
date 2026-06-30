package exercises.beginner.p004_area_of_rectangle;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testArea() {
    assertThat(Solution.solve(5.0, 4.0)).isCloseTo(20.0, Offset.offset(0.001));
    assertThat(Solution.solve(0.0, 10.0)).isCloseTo(0.0, Offset.offset(0.001));
  }
}
