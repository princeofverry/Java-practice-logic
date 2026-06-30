package exercises.easy.p041_reverse_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testReverse() {
    assertThat(Solution.solve(1234)).isEqualTo(4321);
    assertThat(Solution.solve(-123)).isEqualTo(-321);
    assertThat(Solution.solve(120)).isEqualTo(21);
    assertThat(Solution.solve(0)).isEqualTo(0);
    assertThat(Solution.solve(1534236469)).isEqualTo(0); // overflow case
  }
}
