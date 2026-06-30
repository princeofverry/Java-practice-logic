package exercises.medium.p086_product_except_self;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testProduct() {
    assertThat(Solution.solve(new int[] {1, 2, 3, 4})).containsExactly(24, 12, 8, 6);
  }
}
