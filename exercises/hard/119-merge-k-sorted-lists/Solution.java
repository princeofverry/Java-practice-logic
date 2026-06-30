package exercises.hard.p119_merge_k_sorted_lists;

import java.util.PriorityQueue;

public class Solution {
  private static class Element implements Comparable<Element> {
    int val, row, col;

    Element(int val, int row, int col) {
      this.val = val;
      this.row = row;
      this.col = col;
    }

    public int compareTo(Element o) {
      return Integer.compare(this.val, o.val);
    }
  }

  public static int[] solve(int[][] lists) {
    if (lists == null || lists.length == 0) return new int[0];

    PriorityQueue<Element> pq = new PriorityQueue<>();
    int totalElements = 0;
    for (int i = 0; i < lists.length; i++) {
      if (lists[i] != null && lists[i].length > 0) {
        pq.offer(new Element(lists[i][0], i, 0));
        totalElements += lists[i].length;
      }
    }

    int[] merged = new int[totalElements];
    int idx = 0;

    while (!pq.isEmpty()) {
      Element curr = pq.poll();
      merged[idx++] = curr.val;
      int nextCol = curr.col + 1;
      if (nextCol < lists[curr.row].length) {
        pq.offer(new Element(lists[curr.row][nextCol], curr.row, nextCol));
      }
    }
    return merged;
  }
}
