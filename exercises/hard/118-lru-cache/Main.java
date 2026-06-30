package exercises.hard.p118_lru_cache;

public class Main {
  public static void main(String[] args) {
    int[] res = Solution.solve(new String[] {"put"}, new int[] {1}, new int[] {10}, 1);
    System.out.println(res[0]);
  }
}
