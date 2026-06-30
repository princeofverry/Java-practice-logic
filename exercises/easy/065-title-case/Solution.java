package exercises.easy.p065_title_case;

public class Solution {
  public static String solve(String s) {
    if (s == null) return null;
    char[] arr = s.toCharArray();
    boolean isNewWord = true;
    for (int i = 0; i < arr.length; i++) {
      if (arr[i] == ' ') {
        isNewWord = true;
      } else if (isNewWord) {
        arr[i] = Character.toUpperCase(arr[i]);
        isNewWord = false;
      } else {
        arr[i] = Character.toLowerCase(arr[i]);
      }
    }
    return new String(arr);
  }
}
