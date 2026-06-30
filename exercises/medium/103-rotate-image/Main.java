package exercises.medium.p103_rotate_image;

public class Main {
  public static void main(String[] args) {
    int[][] mat = Solution.solve(new int[][] {{1, 2}, {3, 4}});
    System.out.println(mat[0][0] + " " + mat[0][1]);
  }
}
