package exercises.medium.p097_find_all_duplicates;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testDuplicates() {
    List<Integer> res = Solution.solve(new int[] {4, 3, 2, 7, 8, 2, 3, 1});
    assertThat(res).containsExactlyInAnyOrder(2, 3);
  }
}
