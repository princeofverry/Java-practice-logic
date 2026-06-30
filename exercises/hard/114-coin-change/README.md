# README: 114 - Coin Change Problem

## Problem Understanding
The goal is to solve: Determine the minimum number of coins needed to make up a target amount. If the amount cannot be made up, return -1.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Dynamic Programming (Tabulation) pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Dynamic Programming (Tabulation) pattern.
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
