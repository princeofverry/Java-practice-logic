package exercises.beginner.p034_area_of_triangle;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTriangleArea() {
    assertThat(Solution.solve(5.0, 4.0)).isCloseTo(10.0, Offset.offset(0.001));
  }
}
