package exercises.easy.p056_rotate_array;

public class Main {
  public static void main(String[] args) {
    int[] rotated = Solution.solve(new int[] {1, 2, 3, 4, 5}, 2);
    for (int x : rotated) System.out.print(x + " ");
  }
}
