package exercises.medium.p103_rotate_image;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testRotate() {
    int[][] matrix = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    Solution.solve(matrix);
    assertThat(matrix[0]).containsExactly(7, 4, 1);
    assertThat(matrix[1]).containsExactly(8, 5, 2);
    assertThat(matrix[2]).containsExactly(9, 6, 3);
  }
}
