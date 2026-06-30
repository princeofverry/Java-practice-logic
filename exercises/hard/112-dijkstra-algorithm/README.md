# README: 112 - Dijkstra's Algorithm

## Problem Understanding
The goal is to solve: Calculate shortest distance from source vertex to all other vertices. Graph has weights (edges: [[u, v, weight]]). Return integer array of shortest path costs. Blocked nodes costs default to -1.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Shortest Path (Greedy) pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Shortest Path (Greedy) pattern.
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
