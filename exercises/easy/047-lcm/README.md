# README: 047 - Least Common Multiple (LCM)

## Problem Understanding
The goal is to solve: Calculate the Least Common Multiple (LCM) of two non-negative integers a and b. Formula: LCM(a, b) = (a * b) / GCD(a, b). Return 0 if either is 0.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with GCD derivation pattern.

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
