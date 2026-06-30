package exercises.hard.p112_dijkstra_algorithm;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

public class Solution {
  private static class Node implements Comparable<Node> {
    int id, dist;

    Node(int id, int dist) {
      this.id = id;
      this.dist = dist;
    }

    public int compareTo(Node o) {
      return Integer.compare(this.dist, o.dist);
    }
  }

  public static int[] solve(int numVertices, int[][] edges, int source) {
    List<List<Node>> adj = new ArrayList<>();
    for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
    for (int[] edge : edges) {
      adj.get(edge[0]).add(new Node(edge[1], edge[2]));
      adj.get(edge[1]).add(new Node(edge[0], edge[2])); // undirected
    }

    int[] dist = new int[numVertices];
    java.util.Arrays.fill(dist, -1);
    dist[source] = 0;

    PriorityQueue<Node> pq = new PriorityQueue<>();
    pq.offer(new Node(source, 0));

    while (!pq.isEmpty()) {
      Node curr = pq.poll();
      int u = curr.id;
      int d = curr.dist;

      if (d > dist[u] && dist[u] != -1) continue;

      for (Node neighbor : adj.get(u)) {
        int v = neighbor.id;
        int weight = neighbor.dist;
        int newDist = d + weight;
        if (dist[v] == -1 || newDist < dist[v]) {
          dist[v] = newDist;
          pq.offer(new Node(v, newDist));
        }
      }
    }
    return dist;
  }
}
