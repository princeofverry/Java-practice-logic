package exercises.easy.p054_char_frequency_array;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testFrequency() {
    int[] res = Solution.solve("cab");
    assertThat(res[0]).isEqualTo(1); // 'a'
    assertThat(res[1]).isEqualTo(1); // 'b'
    assertThat(res[2]).isEqualTo(1); // 'c'
    assertThat(Solution.solve(null)).hasSize(26);
  }
}
