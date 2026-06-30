package exercises.easy.p061_merge_sorted_arrays;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMerge() {
    assertThat(Solution.solve(new int[] {1, 3, 5}, new int[] {2, 4, 6}))
        .containsExactly(1, 2, 3, 4, 5, 6);
  }
}
