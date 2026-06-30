package exercises.easy.p064_count_vowels_consonants;

public class Main {
  public static void main(String[] args) {
    int[] res = Solution.solve("Hello");
    System.out.println("V: " + res[0] + ", C: " + res[1]);
  }
}
