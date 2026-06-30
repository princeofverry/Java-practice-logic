package exercises.easy.p050_insertion_sort;

public class Main {
  public static void main(String[] args) {
    int[] sorted = Solution.solve(new int[] {12, 11, 13, 5, 6});
    for (int x : sorted) System.out.print(x + " ");
  }
}
