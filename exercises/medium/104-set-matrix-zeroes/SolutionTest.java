package exercises.medium.p104_set_matrix_zeroes;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testZeroes() {
    int[][] matrix = {{1, 1, 1}, {1, 0, 1}, {1, 1, 1}};
    Solution.solve(matrix);
    assertThat(matrix[0]).containsExactly(1, 0, 1);
    assertThat(matrix[1]).containsExactly(0, 0, 0);
  }
}
