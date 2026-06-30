package exercises.beginner.p033_character_classification;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testClassification() {
    assertThat(Solution.solve('a')).isEqualTo("Letter");
    assertThat(Solution.solve('9')).isEqualTo("Digit");
    assertThat(Solution.solve('#')).isEqualTo("Symbol");
  }
}
