package exercises.easy.p059_pascal_triangle;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPascal() {
    List<List<Integer>> res = Solution.solve(5);
    assertThat(res).hasSize(5);
    assertThat(res.get(4)).containsExactly(1, 4, 6, 4, 1);
  }
}
