package exercises.hard.p107_n_queens;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  private static void dfs(int row, int n, int[] queens, List<List<String>> res) {
    if (row == n) {
      res.add(drawBoard(queens, n));
      return;
    }
    for (int col = 0; col < n; col++) {
      if (isValid(row, col, queens)) {
        queens[row] = col;
        dfs(row + 1, n, queens, res);
      }
    }
  }

  private static boolean isValid(int row, int col, int[] queens) {
    for (int i = 0; i < row; i++) {
      int otherCol = queens[i];
      if (otherCol == col) return false; // same column
      if (Math.abs(otherCol - col) == Math.abs(i - row)) return false; // diagonal
    }
    return true;
  }

  private static List<String> drawBoard(int[] queens, int n) {
    List<String> board = new ArrayList<>();
    for (int i = 0; i < n; i++) {
      char[] row = new char[n];
      java.util.Arrays.fill(row, '.');
      row[queens[i]] = 'Q';
      board.add(new String(row));
    }
    return board;
  }

  public static List<List<String>> solve(int n) {
    List<List<String>> res = new ArrayList<>();
    if (n <= 0) return res;
    dfs(0, n, new int[n], res);
    return res;
  }
}
