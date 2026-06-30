package exercises.beginner.p014_multiples_of_k;

public class Main {
  public static void main(String[] args) {
    for (int x : Solution.solve(1, 10, 3)) {
      System.out.println(x);
    }
  }
}
