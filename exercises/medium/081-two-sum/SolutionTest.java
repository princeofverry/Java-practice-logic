package exercises.medium.p081_two_sum;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTwoSum() {
    assertThat(Solution.solve(new int[] {2, 7, 11, 15}, 9)).containsExactly(0, 1);
    assertThat(Solution.solve(new int[] {3, 2, 4}, 6)).containsExactly(1, 2);
  }
}
