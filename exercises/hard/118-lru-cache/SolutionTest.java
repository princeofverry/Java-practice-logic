package exercises.hard.p118_lru_cache;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCache() {
    String[] ops = {"put", "put", "get", "put", "get", "put", "get", "get", "get"};
    int[] keys = {1, 2, 1, 3, 2, 4, 1, 3, 4};
    int[] vals = {1, 2, 0, 3, 0, 4, 0, 0, 0};
    assertThat(Solution.solve(ops, keys, vals, 2)).containsExactly(0, 0, 1, 0, -1, 0, -1, 3, 4);
  }
}
