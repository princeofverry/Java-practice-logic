package exercises.beginner.p021_multiplication_table;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testTable() {
    assertThat(Solution.solve(5)).containsExactly(5, 10, 15, 20, 25, 30, 35, 40, 45, 50);
  }
}
