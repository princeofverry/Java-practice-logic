package exercises.medium.p096_container_with_most_water;

public class Solution {
  public static int solve(int[] height) {
    if (height == null) return 0;
    int maxArea = 0;
    int left = 0;
    int right = height.length - 1;
    while (left < right) {
      int w = right - left;
      int h = Math.min(height[left], height[right]);
      maxArea = Math.max(maxArea, w * h);
      if (height[left] < height[right]) {
        left++;
      } else {
        right--;
      }
    }
    return maxArea;
  }
}
