package exercises.easy.p077_star_diamond;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testDiamond() {
    List<String> res = Solution.solve(2);
    assertThat(res).containsExactly(" *", "***", " *");
  }
}
