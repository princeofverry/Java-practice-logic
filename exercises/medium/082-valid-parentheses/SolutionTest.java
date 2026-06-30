package exercises.medium.p082_valid_parentheses;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testParentheses() {
    assertThat(Solution.solve("()[]{}")).isTrue();
    assertThat(Solution.solve("(]")).isFalse();
    assertThat(Solution.solve("([)]")).isFalse();
  }
}
