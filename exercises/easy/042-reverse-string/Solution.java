package exercises.easy.p042_reverse_string;

public class Solution {
  public static String solve(String s) {
    if (s == null) return null;
    char[] chars = s.toCharArray();
    int left = 0, right = chars.length - 1;
    while (left < right) {
      char temp = chars[left];
      chars[left] = chars[right];
      chars[right] = temp;
      left++;
      right--;
    }
    return new String(chars);
  }
}
