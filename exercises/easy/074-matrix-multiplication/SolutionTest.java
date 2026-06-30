package exercises.easy.p074_matrix_multiplication;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMultiply() {
    int[][] a = {{1, 2}, {3, 4}};
    int[][] b = {{5, 6}, {7, 8}};
    int[][] res = Solution.solve(a, b);
    assertThat(res[0]).containsExactly(19, 22);
    assertThat(res[1]).containsExactly(43, 50);
  }
}
