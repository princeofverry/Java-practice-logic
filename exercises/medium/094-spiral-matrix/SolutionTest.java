package exercises.medium.p094_spiral_matrix;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSpiral() {
    int[][] matrix = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    List<Integer> res = Solution.solve(matrix);
    assertThat(res).containsExactly(1, 2, 3, 6, 9, 8, 7, 4, 5);
  }
}
