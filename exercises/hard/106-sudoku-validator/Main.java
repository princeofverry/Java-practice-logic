package exercises.hard.p106_sudoku_validator;

public class Main {
  public static void main(String[] args) {
    char[][] board = new char[9][9];
    for (int i = 0; i < 9; i++) java.util.Arrays.fill(board[i], '.');
    System.out.println(Solution.solve(board));
  }
}
