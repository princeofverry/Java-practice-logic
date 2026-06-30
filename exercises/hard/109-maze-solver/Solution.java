package exercises.hard.p109_maze_solver;

import java.util.LinkedList;
import java.util.Queue;

public class Solution {
  public static int solve(int[][] maze) {
    if (maze == null || maze.length == 0 || maze[0].length == 0 || maze[0][0] == 1) return -1;
    int rows = maze.length;
    int cols = maze[0].length;
    if (maze[rows - 1][cols - 1] == 1) return -1;

    int[][] dirs = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
    Queue<int[]> q = new LinkedList<>();
    boolean[][] visited = new boolean[rows][cols];

    q.offer(new int[] {0, 0, 1});
    visited[0][0] = true;

    while (!q.isEmpty()) {
      int[] curr = q.poll();
      int r = curr[0];
      int c = curr[1];
      int dist = curr[2];

      if (r == rows - 1 && c == cols - 1) {
        return dist;
      }

      for (int[] d : dirs) {
        int nr = r + d[0];
        int nc = c + d[1];
        if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && maze[nr][nc] == 0 && !visited[nr][nc]) {
          visited[nr][nc] = true;
          q.offer(new int[] {nr, nc, dist + 1});
        }
      }
    }
    return -1;
  }
}
