package exercises.medium.p084_merge_sorted_array_inplace;

public class Main {
  public static void main(String[] args) {
    int[] nums1 = new int[] {1, 0};
    Solution.solve(nums1, 1, new int[] {2}, 1);
    System.out.println(nums1[0] + ", " + nums1[1]);
  }
}
