package exercises.medium.p087_kadanes_algorithm;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testKadane() {
    assertThat(Solution.solve(new int[] {-2, 1, -3, 4, -1, 2, 1, -5, 4}))
        .isEqualTo(6); // [4,-1,2,1] has sum 6
    assertThat(Solution.solve(new int[] {1})).isEqualTo(1);
  }
}
