package exercises.hard.p107_n_queens;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testQueens() {
    List<List<String>> res = Solution.solve(4);
    assertThat(res).hasSize(2);
  }
}
