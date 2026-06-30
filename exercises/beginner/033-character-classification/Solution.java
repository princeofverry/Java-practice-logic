package exercises.beginner.p033_character_classification;

public class Solution {
  public static String solve(char c) {
    if (Character.isLetter(c)) return "Letter";
    if (Character.isDigit(c)) return "Digit";
    return "Symbol";
  }
}
