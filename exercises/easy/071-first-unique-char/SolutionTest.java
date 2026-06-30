package exercises.easy.p071_first_unique_char;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testUnique() {
    assertThat(Solution.solve("leetcode")).isEqualTo(0); // 'l' is unique
    assertThat(Solution.solve("loveleetcode")).isEqualTo(2); // 'v' is unique
    assertThat(Solution.solve("aabb")).isEqualTo(-1);
  }
}
