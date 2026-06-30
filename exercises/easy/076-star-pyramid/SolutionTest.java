package exercises.easy.p076_star_pyramid;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPyramid() {
    List<String> res = Solution.solve(3);
    assertThat(res).containsExactly("  *", " ***", "*****");
  }
}
