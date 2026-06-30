package exercises.easy.p054_char_frequency_array;

public class Solution {
  public static int[] solve(String s) {
    int[] freq = new int[26];
    if (s == null) return freq;
    for (int i = 0; i < s.length(); i++) {
      char c = s.charAt(i);
      if (c >= 'a' && c <= 'z') {
        freq[c - 'a']++;
      }
    }
    return freq;
  }
}
