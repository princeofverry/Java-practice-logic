package exercises.hard.p111_dfs_graph;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testDFS() {
    int[][] edges = {{0, 1}, {0, 2}, {1, 3}};
    List<Integer> res = Solution.solve(4, edges, 0);
    assertThat(res.get(0)).isEqualTo(0);
    assertThat(res).containsExactlyInAnyOrder(0, 1, 2, 3);
  }
}
