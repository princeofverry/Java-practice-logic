# 110 - BFS Graph Traversal

## Difficulty
Hard

## Problem Description
Traverse a graph using Breadth-First Search (BFS) starting from node 'start'. Graph represented by vertices count and edges list [[u1, v1], [u2, v2]]. Return visited node list.

## Input Format
int numVertices, int[][] edges, int start.

## Output Format
List<Integer> visitedNodes.

## Constraints
vertices indices 0 to numVertices-1

## Examples
### Example 1
**Input:**
```text
{"numVertices": 4, "edges": [[0, 1], [0, 2], [1, 3], [2, 3]], "start": 0}
```
**Output:**
```text
[0, 1, 2, 3]
```

## Hints
<details>
<summary>Hint 1</summary>
Build adjacency list representation first
</details>

<details>
<summary>Hint 2</summary>
Enqueue start vertex, mark it visited
</details>

<details>
<summary>Hint 3</summary>
Iterate neighbors, enqueueing unvisited ones
</details>


