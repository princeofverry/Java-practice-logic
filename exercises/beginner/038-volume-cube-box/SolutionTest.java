package exercises.beginner.p038_volume_cube_box;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testVolume() {
    assertThat(Solution.solve(2.0, 3.0, 4.0)).isCloseTo(24.0, Offset.offset(0.001));
  }
}
