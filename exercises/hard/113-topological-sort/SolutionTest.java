package exercises.hard.p113_topological_sort;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTopo() {
    int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
    int[] res = Solution.solve(4, edges);
    assertThat(res).containsExactly(0, 1, 2, 3);
  }
}
