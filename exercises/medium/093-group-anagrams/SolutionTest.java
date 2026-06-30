package exercises.medium.p093_group_anagrams;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testGroup() {
    String[] strs = {"eat", "tea", "tan", "ate", "nat", "bat"};
    List<List<String>> res = Solution.solve(strs);
    assertThat(res).hasSize(3);
  }
}
