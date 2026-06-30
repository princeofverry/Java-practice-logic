package exercises.hard.p109_maze_solver;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testMaze() {
    int[][] maze = {
      {0, 0, 0},
      {1, 1, 0},
      {0, 0, 0}
    };
    assertThat(Solution.solve(maze)).isEqualTo(5);
  }
}
