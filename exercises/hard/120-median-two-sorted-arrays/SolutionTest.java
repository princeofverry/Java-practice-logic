package exercises.hard.p120_median_two_sorted_arrays;

import static org.assertj.core.api.Assertions.assertThat;

import org.assertj.core.data.Offset;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMedian() {
    assertThat(Solution.solve(new int[] {1, 3}, new int[] {2}))
        .isCloseTo(2.0, Offset.offset(0.001));
    assertThat(Solution.solve(new int[] {1, 2}, new int[] {3, 4}))
        .isCloseTo(2.5, Offset.offset(0.001));
  }
}
