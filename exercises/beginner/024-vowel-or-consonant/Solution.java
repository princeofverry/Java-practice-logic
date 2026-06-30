package exercises.beginner.p024_vowel_or_consonant;

public class Solution {
  public static boolean solve(char c) {
    char lower = Character.toLowerCase(c);
    return lower == 'a' || lower == 'e' || lower == 'i' || lower == 'o' || lower == 'u';
  }
}
