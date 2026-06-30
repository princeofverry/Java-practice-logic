package exercises.beginner.p007_positive_negative_zero;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testLogic() {
    assertThat(Solution.solve(5)).isEqualTo("Positive");
    assertThat(Solution.solve(-10)).isEqualTo("Negative");
    assertThat(Solution.solve(0)).isEqualTo("Zero");
  }
}
