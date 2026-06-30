package exercises.hard.p111_dfs_graph;

import java.util.ArrayList;
import java.util.List;

public class Solution {
  private static void dfs(
      int curr, List<List<Integer>> adj, boolean[] visited, List<Integer> order) {
    visited[curr] = true;
    order.add(curr);
    for (int neighbor : adj.get(curr)) {
      if (!visited[neighbor]) {
        dfs(neighbor, adj, visited, order);
      }
    }
  }

  public static List<Integer> solve(int numVertices, int[][] edges, int start) {
    List<List<Integer>> adj = new ArrayList<>();
    for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
    for (int[] edge : edges) {
      adj.get(edge[0]).add(edge[1]);
      adj.get(edge[1]).add(edge[0]); // undirected
    }

    List<Integer> visitedOrder = new ArrayList<>();
    boolean[] visited = new boolean[numVertices];
    dfs(start, adj, visited, visitedOrder);
    return visitedOrder;
  }
}
