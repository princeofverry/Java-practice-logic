package exercises.easy.p064_count_vowels_consonants;

public class Solution {
  public static int[] solve(String s) {
    if (s == null) return new int[] {0, 0};
    int vowels = 0, consonants = 0;
    String sLower = s.toLowerCase();
    for (int i = 0; i < sLower.length(); i++) {
      char c = sLower.charAt(i);
      if (c >= 'a' && c <= 'z') {
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') {
          vowels++;
        } else {
          consonants++;
        }
      }
    }
    return new int[] {vowels, consonants};
  }
}
