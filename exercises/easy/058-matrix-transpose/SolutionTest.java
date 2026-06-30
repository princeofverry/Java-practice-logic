package exercises.easy.p058_matrix_transpose;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTranspose() {
    int[][] matrix = {{1, 2, 3}, {4, 5, 6}};
    int[][] transposed = Solution.solve(matrix);
    assertThat(transposed.length).isEqualTo(3);
    assertThat(transposed[0]).containsExactly(1, 4);
  }
}
