package exercises.easy.p047_lcm;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLcm() {
    assertThat(Solution.solve(12, 18)).isEqualTo(36);
    assertThat(Solution.solve(5, 7)).isEqualTo(35);
    assertThat(Solution.solve(0, 10)).isEqualTo(0);
  }
}
