# 113 - Topological Sort

## Difficulty
Hard

## Problem Description
Perform topological sort on a Directed Acyclic Graph (DAG). Graph has numVertices and edges [[u, v] (directed u -> v)]. Return sorted vertex array order. If cycle detected, return empty array.

## Input Format
int numVertices, int[][] edges.

## Output Format
int[] topoOrder.

## Constraints
Graph must be Directed Acyclic Graph

## Examples
### Example 1
**Input:**
```text
{"numVertices": 4, "edges": [[0, 1], [0, 2], [1, 3], [2, 3]]}
```
**Output:**
```text
[0, 1, 2, 3]
```

## Hints
<details>
<summary>Hint 1</summary>
Calculate in-degrees of all vertices first
</details>

<details>
<summary>Hint 2</summary>
Enqueue all nodes with in-degree == 0
</details>

<details>
<summary>Hint 3</summary>
Reduce neighbor in-degrees as you poll and track visited count
</details>


