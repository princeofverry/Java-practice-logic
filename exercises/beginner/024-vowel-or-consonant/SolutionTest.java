package exercises.beginner.p024_vowel_or_consonant;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testVowels() {
    assertThat(Solution.solve('a')).isTrue();
    assertThat(Solution.solve('E')).isTrue();
    assertThat(Solution.solve('z')).isFalse();
  }
}
