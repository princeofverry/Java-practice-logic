package exercises.easy.p063_anagram_check;

public class Solution {
  public static boolean solve(String s, String t) {
    if (s == null || t == null || s.length() != t.length()) {
      return false;
    }
    int[] counts = new int[256]; // supports extended ASCII
    for (int i = 0; i < s.length(); i++) {
      counts[Character.toLowerCase(s.charAt(i))]++;
      counts[Character.toLowerCase(t.charAt(i))]--;
    }
    for (int count : counts) {
      if (count != 0) return false;
    }
    return true;
  }
}
