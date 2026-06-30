package exercises.easy.p072_happy_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testHappy() {
    assertThat(Solution.solve(19)).isTrue();
    assertThat(Solution.solve(2)).isFalse();
  }
}
