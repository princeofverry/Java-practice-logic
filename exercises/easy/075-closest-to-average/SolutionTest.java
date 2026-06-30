package exercises.easy.p075_closest_to_average;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testClosest() {
    assertThat(Solution.solve(new int[] {1, 2, 8, 9}))
        .isEqualTo(2); // Avg = 5. Diff for 2 is 3, for 8 is 3. 2 comes first.
    assertThat(Solution.solve(new int[] {1, 10, 100})).isEqualTo(10); // Avg = 37. Closest is 10.
    assertThat(Solution.solve(null)).isEqualTo(0);
  }
}
