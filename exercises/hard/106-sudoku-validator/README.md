# README: 106 - Sudoku Validator

## Problem Understanding
The goal is to solve: Validate a 9x9 Sudoku board. Only the filled cells need to be validated according to the Sudoku rules: each row, each column, and each of the 9 3x3 sub-boxes must contain digits 1-9 without repetition. Empty cells are marked with '.'.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Matrix Hashing pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Matrix Hashing pattern.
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
