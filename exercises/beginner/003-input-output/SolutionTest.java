package exercises.beginner.p003_input_output;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testFormatting() {
    assertThat(Solution.solve("Alice", 25)).isEqualTo("Hello Alice, you are 25 years old.");
    assertThat(Solution.solve("Bob", 0)).isEqualTo("Hello Bob, you are 0 years old.");
  }
}
