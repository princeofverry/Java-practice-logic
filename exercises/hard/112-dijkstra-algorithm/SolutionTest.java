package exercises.hard.p112_dijkstra_algorithm;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testDijkstra() {
    int[][] edges = {{0, 1, 4}, {0, 2, 1}, {2, 1, 2}, {1, 3, 1}, {2, 3, 5}};
    int[] res = Solution.solve(4, edges, 0);
    assertThat(res).containsExactly(0, 3, 1, 4);
  }
}
