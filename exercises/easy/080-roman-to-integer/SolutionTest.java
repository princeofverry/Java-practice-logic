package exercises.easy.p080_roman_to_integer;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testRoman() {
    assertThat(Solution.solve("III")).isEqualTo(3);
    assertThat(Solution.solve("LVIII")).isEqualTo(58);
    assertThat(Solution.solve("MCMXCIV")).isEqualTo(1994);
  }
}
