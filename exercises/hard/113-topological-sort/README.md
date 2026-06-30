# README: 113 - Topological Sort

## Problem Understanding
The goal is to solve: Perform topological sort on a Directed Acyclic Graph (DAG). Graph has numVertices and edges [[u, v] (directed u -> v)]. Return sorted vertex array order. If cycle detected, return empty array.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Kahn's Algorithm (BFS) pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Kahn's Algorithm (BFS) pattern.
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
