package exercises.easy.p048_bubble_sort;

public class Main {
  public static void main(String[] args) {
    int[] sorted = Solution.solve(new int[] {5, 1, 4, 2, 8});
    for (int x : sorted) System.out.print(x + " ");
  }
}
