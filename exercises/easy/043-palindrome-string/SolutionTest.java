package exercises.easy.p043_palindrome_string;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testPalindrome() {
    assertThat(Solution.solve("A man, a plan, a canal: Panama")).isTrue();
    assertThat(Solution.solve("race a car")).isFalse();
    assertThat(Solution.solve("   ")).isTrue();
    assertThat(Solution.solve(null)).isFalse();
  }
}
