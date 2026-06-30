package exercises.easy.p064_count_vowels_consonants;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testCount() {
    assertThat(Solution.solve("Hello World!")).containsExactly(3, 7);
    assertThat(Solution.solve(null)).containsExactly(0, 0);
  }
}
