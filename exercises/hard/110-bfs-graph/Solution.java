package exercises.hard.p110_bfs_graph;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class Solution {
  public static List<Integer> solve(int numVertices, int[][] edges, int start) {
    List<List<Integer>> adj = new ArrayList<>();
    for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
    for (int[] edge : edges) {
      adj.get(edge[0]).add(edge[1]);
      adj.get(edge[1]).add(edge[0]); // undirected
    }

    List<Integer> visitedOrder = new ArrayList<>();
    boolean[] visited = new boolean[numVertices];
    Queue<Integer> q = new LinkedList<>();

    q.offer(start);
    visited[start] = true;

    while (!q.isEmpty()) {
      int curr = q.poll();
      visitedOrder.add(curr);
      for (int neighbor : adj.get(curr)) {
        if (!visited[neighbor]) {
          visited[neighbor] = true;
          q.offer(neighbor);
        }
      }
    }
    return visitedOrder;
  }
}
