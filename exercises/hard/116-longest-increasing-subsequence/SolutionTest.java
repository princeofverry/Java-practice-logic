package exercises.hard.p116_longest_increasing_subsequence;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLIS() {
    assertThat(Solution.solve(new int[] {10, 9, 2, 5, 3, 7, 101, 18}))
        .isEqualTo(4); // [2, 3, 7, 101]
  }
}
