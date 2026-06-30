package exercises.easy.p043_palindrome_string;

public class Solution {
  public static boolean solve(String s) {
    if (s == null) return false;
    int left = 0, right = s.length() - 1;
    while (left < right) {
      char cl = s.charAt(left);
      char cr = s.charAt(right);
      if (!Character.isLetterOrDigit(cl)) {
        left++;
      } else if (!Character.isLetterOrDigit(cr)) {
        right--;
      } else {
        if (Character.toLowerCase(cl) != Character.toLowerCase(cr)) {
          return false;
        }
        left++;
        right--;
      }
    }
    return true;
  }
}
