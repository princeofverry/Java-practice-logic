package exercises.easy.p058_matrix_transpose;

public class Main {
  public static void main(String[] args) {
    int[][] transposed = Solution.solve(new int[][] {{1, 2}});
    System.out.println("Transposed rows: " + transposed.length);
  }
}
