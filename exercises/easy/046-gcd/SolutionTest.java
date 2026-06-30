package exercises.easy.p046_gcd;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testGcd() {
    assertThat(Solution.solve(48, 18)).isEqualTo(6);
    assertThat(Solution.solve(56, 15)).isEqualTo(1);
    assertThat(Solution.solve(0, 5)).isEqualTo(5);
    assertThat(Solution.solve(10, 0)).isEqualTo(10);
  }
}
