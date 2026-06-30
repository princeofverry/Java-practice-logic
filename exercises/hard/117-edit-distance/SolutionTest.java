package exercises.hard.p117_edit_distance;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testEdit() {
    assertThat(Solution.solve("horse", "ros")).isEqualTo(3);
  }
}
