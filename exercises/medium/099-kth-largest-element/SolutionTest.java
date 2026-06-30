package exercises.medium.p099_kth_largest_element;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testKth() {
    assertThat(Solution.solve(new int[] {3, 2, 1, 5, 6, 4}, 2)).isEqualTo(5);
  }
}
