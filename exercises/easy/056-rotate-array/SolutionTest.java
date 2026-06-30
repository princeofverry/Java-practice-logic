package exercises.easy.p056_rotate_array;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testRotate() {
    int[] arr = new int[] {1, 2, 3, 4, 5, 6, 7};
    Solution.solve(arr, 3);
    assertThat(arr).containsExactly(5, 6, 7, 1, 2, 3, 4);
  }
}
