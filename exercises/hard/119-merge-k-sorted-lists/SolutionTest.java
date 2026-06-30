package exercises.hard.p119_merge_k_sorted_lists;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMerge() {
    int[][] lists = {
      {1, 4, 5},
      {1, 3, 4},
      {2, 6}
    };
    assertThat(Solution.solve(lists)).containsExactly(1, 1, 2, 3, 4, 4, 5, 6);
  }
}
