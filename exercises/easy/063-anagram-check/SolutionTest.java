package exercises.easy.p063_anagram_check;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testAnagram() {
    assertThat(Solution.solve("anagram", "nagaram")).isTrue();
    assertThat(Solution.solve("rat", "car")).isFalse();
    assertThat(Solution.solve(null, "car")).isFalse();
  }
}
