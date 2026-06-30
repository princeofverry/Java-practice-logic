package exercises.easy.p080_roman_to_integer;

public class Solution {
  private static int getValue(char c) {
    return switch (c) {
      case 'I' -> 1;
      case 'V' -> 5;
      case 'X' -> 10;
      case 'L' -> 50;
      case 'C' -> 100;
      case 'D' -> 500;
      case 'M' -> 1000;
      default -> 0;
    };
  }

  public static int solve(String s) {
    if (s == null || s.isEmpty()) return 0;
    int total = 0;
    int n = s.length();
    for (int i = 0; i < n; i++) {
      int current = getValue(s.charAt(i));
      if (i + 1 < n && getValue(s.charAt(i + 1)) > current) {
        total -= current;
      } else {
        total += current;
      }
    }
    return total;
  }
}
