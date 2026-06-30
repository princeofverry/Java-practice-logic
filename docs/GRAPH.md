# Graph Representations and Algorithms

Graphs are versatile structures for modeling relationships between objects. This guide details graph representations, traversals, shortest path, and Minimum Spanning Tree (MST) algorithms.

---

## Graph Representations

Consider a graph with vertices $V$ and edges $E$.

```text
      0 --- 1
      |    /|
      |   / |
      |  /  |
      2 --- 3
```

### 1. Adjacency Matrix
A 2D array `int[][] matrix = new int[V][V]`.
*   **Space**: $O(V^2)$
*   **Edge Lookup**: $O(1)$
*   **Get Neighbors**: $O(V)$

### 2. Adjacency List
An array of lists: `List<List<Integer>> adj = new ArrayList<>()`.
*   **Space**: $O(V + E)$
*   **Edge Lookup**: $O(\text{degree}(u))$
*   **Get Neighbors**: $O(\text{degree}(u))$

---

## Fundamental Traversals (BFS & DFS)

Let's assume the graph is represented as a directed adjacency list: `List<List<Integer>> adj`.

### 1. Breadth-First Search (BFS)
Traverses level-by-level using a queue. Ideal for finding the shortest path on unweighted graphs.
*   **Time Complexity**: $O(V + E)$
*   **Space Complexity**: $O(V)$
```java
public void bfs(int start, List<List<Integer>> adj, int V) {
    boolean[] visited = new boolean[V];
    Queue<Integer> queue = new ArrayDeque<>();
    
    visited[start] = true;
    queue.offer(start);
    
    while (!queue.isEmpty()) {
        int curr = queue.poll();
        System.out.print(curr + " ");
        
        for (int neighbor : adj.get(curr)) {
            if (!visited[neighbor]) {
                visited[neighbor] = true;
                queue.offer(neighbor);
            }
        }
    }
}
```

### 2. Depth-First Search (DFS)
Explores as deep as possible along each branch before backtracking.
*   **Time Complexity**: $O(V + E)$
*   **Space Complexity**: $O(V)$ (recursion stack)
```java
public void dfs(int start, List<List<Integer>> adj, boolean[] visited) {
    visited[start] = true;
    System.out.print(start + " ");
    
    for (int neighbor : adj.get(start)) {
        if (!visited[neighbor]) {
            dfs(neighbor, adj, visited);
        }
    }
}
```

---

## Topological Sort (DAGs Only)
Linear ordering of vertices such that for every directed edge $u \rightarrow v$, vertex $u$ comes before $v$.

### Kahn's Algorithm (BFS based)
Uses in-degrees to order vertices.
*   **Time Complexity**: $O(V + E)$
*   **Space Complexity**: $O(V)$
```java
public List<Integer> topologicalSortKahn(int V, List<List<Integer>> adj) {
    int[] inDegree = new int[V];
    for (int u = 0; u < V; u++) {
        for (int v : adj.get(u)) {
            inDegree[v]++;
        }
    }
    
    Queue<Integer> queue = new ArrayDeque<>();
    for (int i = 0; i < V; i++) {
        if (inDegree[i] == 0) queue.offer(i);
    }
    
    List<Integer> order = new ArrayList<>();
    while (!queue.isEmpty()) {
        int u = queue.poll();
        order.add(u);
        for (int v : adj.get(u)) {
            if (--inDegree[v] == 0) {
                queue.offer(v);
            }
        }
    }
    
    if (order.size() != V) throw new IllegalStateException("Graph contains a cycle!");
    return order;
}
```

---

## Shortest Path Algorithms

### Dijkstra's Algorithm (Weighted Graph, Non-Negative Weights)
Computes single-source shortest path using a Min-Heap.
*   **Time Complexity**: $O((V + E) \log V)$
*   **Space Complexity**: $O(V)$
```java
public record Edge(int to, int weight) {}
public record NodeDistance(int node, int distance) implements Comparable<NodeDistance> {
    @Override
    public int compareTo(NodeDistance o) {
        return Integer.compare(this.distance, o.distance);
    }
}

public int[] dijkstra(int start, List<List<Edge>> adj, int V) {
    int[] dist = new int[V];
    Arrays.fill(dist, Integer.MAX_VALUE);
    dist[start] = 0;
    
    PriorityQueue<NodeDistance> pq = new PriorityQueue<>();
    pq.offer(new NodeDistance(start, 0));
    
    while (!pq.isEmpty()) {
        NodeDistance curr = pq.poll();
        int u = curr.node();
        
        if (curr.distance() > dist[u]) continue; // Skip outdated paths
        
        for (Edge edge : adj.get(u)) {
            int v = edge.to();
            int w = edge.weight();
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                pq.offer(new NodeDistance(v, dist[v]));
            }
        }
    }
    return dist;
}
```

### Bellman-Ford Algorithm (Handles Negative Weights & Cycle Detection)
*   **Time Complexity**: $O(V \cdot E)$
*   **Space Complexity**: $O(V)$
```java
public record DirectedEdge(int src, int dest, int weight) {}

public int[] bellmanFord(int start, List<DirectedEdge> edges, int V) {
    int[] dist = new int[V];
    Arrays.fill(dist, Integer.MAX_VALUE);
    dist[start] = 0;
    
    // Relax edges V-1 times
    for (int i = 0; i < V - 1; i++) {
        for (DirectedEdge edge : edges) {
            int u = edge.src();
            int v = edge.dest();
            int w = edge.weight();
            if (dist[u] != Integer.MAX_VALUE && dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
            }
        }
    }
    
    // Check for negative weight cycles
    for (DirectedEdge edge : edges) {
        int u = edge.src();
        int v = edge.dest();
        int w = edge.weight();
        if (dist[u] != Integer.MAX_VALUE && dist[u] + w < dist[v]) {
            throw new IllegalStateException("Graph contains a negative weight cycle!");
        }
    }
    return dist;
}
```

---

## Minimum Spanning Tree (MST)

### Kruskal's Algorithm (Using Disjoint Set Union)
Sorts all edges by weight and uses DSU to build the MST.
*   **Time Complexity**: $O(E \log E)$ or $O(E \log V)$
*   **Space Complexity**: $O(V)$
```java
public class UnionFind {
    private final int[] parent;
    private final int[] rank;
    
    public UnionFind(int n) {
        parent = new int[n];
        rank = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
    }
    
    public int find(int i) {
        if (parent[i] == i) return i;
        return parent[i] = find(parent[i]); // Path compression
    }
    
    public boolean union(int i, int j) {
        int rootI = find(i);
        int rootJ = find(j);
        if (rootI != rootJ) {
            if (rank[rootI] < rank[rootJ]) parent[rootI] = rootJ;
            else if (rank[rootI] > rank[rootJ]) parent[rootJ] = rootI;
            else {
                parent[rootJ] = rootI;
                rank[rootI]++;
            }
            return true; // Union successful, no cycle created
        }
        return false; // Cycle detected
    }
}

public List<DirectedEdge> kruskal(List<DirectedEdge> edges, int V) {
    List<DirectedEdge> mst = new ArrayList<>();
    Collections.sort(edges, Comparator.comparingInt(DirectedEdge::weight));
    
    UnionFind uf = new UnionFind(V);
    for (DirectedEdge edge : edges) {
        if (uf.union(edge.src(), edge.dest())) {
            mst.add(edge);
            if (mst.size() == V - 1) break;
        }
    }
    return mst;
}
```
