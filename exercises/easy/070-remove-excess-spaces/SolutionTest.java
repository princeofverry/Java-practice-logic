package exercises.easy.p070_remove_excess_spaces;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testClean() {
    assertThat(Solution.solve("   hello    world   ")).isEqualTo("hello world");
    assertThat(Solution.solve(null)).isNull();
  }
}
