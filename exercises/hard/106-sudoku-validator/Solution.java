package exercises.hard.p106_sudoku_validator;

import java.util.HashSet;
import java.util.Set;

public class Solution {
  public static boolean solve(char[][] board) {
    if (board == null || board.length != 9 || board[0].length != 9) return false;
    Set<String> seen = new HashSet<>();
    for (int i = 0; i < 9; i++) {
      for (int j = 0; j < 9; j++) {
        char number = board[i][j];
        if (number != '.') {
          if (!seen.add(number + " in row " + i)
              || !seen.add(number + " in col " + j)
              || !seen.add(number + " in block " + i / 3 + "-" + j / 3)) {
            return false;
          }
        }
      }
    }
    return true;
  }
}
