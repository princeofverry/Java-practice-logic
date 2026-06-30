package exercises.easy.p055_remove_duplicates_inplace;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testRemove() {
    int[] arr = new int[] {1, 1, 2, 2, 3};
    int len = Solution.solve(arr);
    assertThat(len).isEqualTo(3);
    assertThat(arr[0]).isEqualTo(1);
    assertThat(arr[1]).isEqualTo(2);
    assertThat(arr[2]).isEqualTo(3);
  }
}
