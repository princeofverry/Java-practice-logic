package exercises.medium.p105_permutations;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPermutations() {
    List<List<Integer>> res = Solution.solve(new int[] {1, 2, 3});
    assertThat(res).hasSize(6);
  }
}
