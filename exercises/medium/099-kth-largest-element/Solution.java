package exercises.medium.p099_kth_largest_element;

import java.util.PriorityQueue;

public class Solution {
  public static int solve(int[] nums, int k) {
    PriorityQueue<Integer> minHeap = new PriorityQueue<>();
    for (int num : nums) {
      minHeap.offer(num);
      if (minHeap.size() > k) {
        minHeap.poll();
      }
    }
    return minHeap.peek();
  }
}
