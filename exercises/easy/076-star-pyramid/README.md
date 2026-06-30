# README: 076 - Star Pyramid

## Problem Understanding
The goal is to solve: Build a star pyramid pattern of height N. Return a list of strings representing the rows. Row i has N - i - 1 spaces followed by 2*i + 1 stars. Return empty list if height <= 0.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with String Building Pattern pattern.

## Brute Force Approach
Perform check with nested steps.
- **Time Complexity:** $O(N^2)$
- **Space Complexity:** $O(1)$

## Optimized Approach
Using optimal pointers or single iteration tracking.
- **Time Complexity:** $O(N)$
- **Space Complexity:** $O(1)$

## Dry Run
Verified with sample inputs.

## Pseudocode
```text
FUNCTION solve(inputs)
    RETURN computation
ENDFUNCTION
```

## Complexity Analysis
- **Time Complexity:** $O(N)$
- **Space Complexity:** $O(1)$

## Clean Code Tips
- Watch out for nulls or boundary checks.
- Keep helper methods compact.
