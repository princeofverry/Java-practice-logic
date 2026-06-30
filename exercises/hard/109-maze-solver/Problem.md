# 109 - Maze Solver

## Difficulty
Hard

## Problem Description
Find the shortest path length from top-left (0,0) to bottom-right (M-1, N-1) in a grid maze. 0 represents open space, 1 represents walls. Return -1 if blocked.

## Input Format
int[][] maze.

## Output Format
int shortestPathLength.

## Constraints
maze is M x N

## Examples
### Example 1
**Input:**
```text
{"maze": [[0, 0, 0], [1, 1, 0], [0, 0, 0]]}
```
**Output:**
```text
5
```

## Hints
<details>
<summary>Hint 1</summary>
Use Breadth-First Search (BFS) to find shortest path in unweighted grid
</details>

<details>
<summary>Hint 2</summary>
Store position (row, col) and current path distance in queue
</details>

<details>
<summary>Hint 3</summary>
Maintain a visited array to avoid cycles
</details>


