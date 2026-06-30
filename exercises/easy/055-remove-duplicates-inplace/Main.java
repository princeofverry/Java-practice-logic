package exercises.easy.p055_remove_duplicates_inplace;

public class Main {
  public static void main(String[] args) {
    int[] arr = new int[] {1, 1, 2};
    int len = Solution.solve(arr);
    System.out.println("Unique count: " + len);
  }
}
