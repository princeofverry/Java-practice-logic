package exercises.easy.p050_insertion_sort;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testSort() {
    assertThat(Solution.solve(new int[] {12, 11, 13, 5, 6})).containsExactly(5, 6, 11, 12, 13);
  }
}
