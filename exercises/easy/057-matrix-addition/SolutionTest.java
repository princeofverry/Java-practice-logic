package exercises.easy.p057_matrix_addition;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testAddition() {
    int[][] a = {{1, 2}, {3, 4}};
    int[][] b = {{5, 6}, {7, 8}};
    int[][] sum = Solution.solve(a, b);
    assertThat(sum[0]).containsExactly(6, 8);
    assertThat(sum[1]).containsExactly(10, 12);
  }
}
