# 111 - DFS Graph Traversal

## Difficulty
Hard

## Problem Description
Traverse a graph using Depth-First Search (DFS) starting from node 'start'. Graph represented by vertices count and edges list [[u1, v1], [u2, v2]]. Return visited node list.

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
{"numVertices": 4, "edges": [[0, 1], [0, 2], [1, 3]], "start": 0}
```
**Output:**
```text
[0, 1, 3, 2]
```

## Hints
<details>
<summary>Hint 1</summary>
Construct adjacency list representing nodes connections
</details>

<details>
<summary>Hint 2</summary>
Recursively call dfs helper visiting neighbors
</details>

<details>
<summary>Hint 3</summary>
Verify traversal with standard boolean visited array
</details>


