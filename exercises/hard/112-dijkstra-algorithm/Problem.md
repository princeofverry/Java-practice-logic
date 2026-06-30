# 112 - Dijkstra's Algorithm

## Difficulty
Hard

## Problem Description
Calculate shortest distance from source vertex to all other vertices. Graph has weights (edges: [[u, v, weight]]). Return integer array of shortest path costs. Blocked nodes costs default to -1.

## Input Format
int numVertices, int[][] edges, int source.

## Output Format
int[] shortestDistances.

## Constraints
weights are positive integers

## Examples
### Example 1
**Input:**
```text
{"numVertices": 4, "edges": [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5]], "source": 0}
```
**Output:**
```text
[0, 3, 1, 4]
```

## Hints
<details>
<summary>Hint 1</summary>
Use a PriorityQueue with custom Node class storing vertex and distance
</details>

<details>
<summary>Hint 2</summary>
Initialize distance array with -1 (except source set to 0)
</details>

<details>
<summary>Hint 3</summary>
Relax edges updating distances if shorter path found
</details>


