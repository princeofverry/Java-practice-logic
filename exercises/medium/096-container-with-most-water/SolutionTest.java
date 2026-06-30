package exercises.medium.p096_container_with_most_water;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testWater() {
    assertThat(Solution.solve(new int[] {1, 8, 6, 2, 5, 4, 8, 3, 7})).isEqualTo(49);
  }
}
