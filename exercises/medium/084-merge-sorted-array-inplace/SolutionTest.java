package exercises.medium.p084_merge_sorted_array_inplace;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMerge() {
    int[] nums1 = new int[] {1, 2, 3, 0, 0, 0};
    Solution.solve(nums1, 3, new int[] {2, 5, 6}, 3);
    assertThat(nums1).containsExactly(1, 2, 2, 3, 5, 6);
  }
}
