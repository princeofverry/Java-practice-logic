package exercises.beginner.p002_hello_world;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testHello() {
    assertThat(Solution.solve()).isEqualTo("Hello, World!");
  }
}
