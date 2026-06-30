package exercises.hard.p113_topological_sort;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class Solution {
  public static int[] solve(int numVertices, int[][] edges) {
    List<List<Integer>> adj = new ArrayList<>();
    for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
    int[] inDegree = new int[numVertices];

    for (int[] edge : edges) {
      adj.get(edge[0]).add(edge[1]);
      inDegree[edge[1]]++;
    }

    Queue<Integer> q = new LinkedList<>();
    for (int i = 0; i < numVertices; i++) {
      if (inDegree[i] == 0) q.offer(i);
    }

    int[] order = new int[numVertices];
    int count = 0;

    while (!q.isEmpty()) {
      int curr = q.poll();
      order[count++] = curr;
      for (int neighbor : adj.get(curr)) {
        inDegree[neighbor]--;
        if (inDegree[neighbor] == 0) {
          q.offer(neighbor);
        }
      }
    }

    return (count == numVertices) ? order : new int[0];
  }
}
