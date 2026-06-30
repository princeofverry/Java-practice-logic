# README: 119 - Merge k Sorted Lists

## Problem Understanding
The goal is to solve: Merge k sorted integer lists (represented as a 2D integer array matrix) into a single sorted flat array. Time complexity should be O(N log K) using a Priority Queue.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Min-Heap Merge pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Min-Heap Merge pattern.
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
