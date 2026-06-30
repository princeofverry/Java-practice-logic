package exercises.easy.p045_armstrong_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testArmstrong() {
    assertThat(Solution.solve(153)).isTrue(); // 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153
    assertThat(Solution.solve(370)).isTrue();
    assertThat(Solution.solve(9474)).isTrue(); // 9^4 + 4^4 + 7^4 + 4^4 = 9474
    assertThat(Solution.solve(123)).isFalse();
    assertThat(Solution.solve(-153)).isFalse();
  }
}
