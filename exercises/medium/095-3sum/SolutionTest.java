package exercises.medium.p095_3sum;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void test3Sum() {
    List<List<Integer>> res = Solution.solve(new int[] {-1, 0, 1, 2, -1, -4});
    assertThat(res).hasSize(2); // [-1, -1, 2] and [-1, 0, 1]
  }
}
