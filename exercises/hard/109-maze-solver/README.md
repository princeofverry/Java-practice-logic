# README: 109 - Maze Solver

## Problem Understanding
The goal is to solve: Find the shortest path length from top-left (0,0) to bottom-right (M-1, N-1) in a grid maze. 0 represents open space, 1 represents walls. Return -1 if blocked.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with BFS / Shortest Path pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal BFS / Shortest Path pattern.
- **Time Complexity:** $O(N \log N)$ or $O(N)$
- **Space Complexity:** $O(N)$

## Dry Run
Traced inputs matching solution outputs.

## Pseudocode
```text
FUNCTION solve(inputs)
    RETURN computation
ENDFUNCTION
```

## Complexity Analysis
- **Time Complexity:** $O(N \log N)$
- **Space Complexity:** $O(N)$

## Clean Code Tips
- Leverage modern helper data structures.
- Keep recursive steps clear and documented.
