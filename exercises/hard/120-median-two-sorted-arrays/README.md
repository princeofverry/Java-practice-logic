# README: 120 - Median of Two Sorted Arrays

## Problem Understanding
The goal is to solve: Find the median of two sorted arrays nums1 and nums2. Overall run time complexity must be O(log(M+N)). Return double representation.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Partitioning Binary Search pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Partitioning Binary Search pattern.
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
