package exercises.easy.p044_palindrome_number;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPalindrome() {
    assertThat(Solution.solve(121)).isTrue();
    assertThat(Solution.solve(-121)).isFalse();
    assertThat(Solution.solve(10)).isFalse();
    assertThat(Solution.solve(0)).isTrue();
  }
}
