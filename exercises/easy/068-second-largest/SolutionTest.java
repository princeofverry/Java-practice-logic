package exercises.easy.p068_second_largest;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSecond() {
    assertThat(Solution.solve(new int[] {12, 35, 1, 10, 34, 1})).isEqualTo(34);
    assertThat(Solution.solve(new int[] {10, 10, 10})).isEqualTo(Integer.MIN_VALUE);
  }
}
