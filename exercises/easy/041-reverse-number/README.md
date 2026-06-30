# README: 041 - Reverse Number

## Problem Understanding
The goal is to solve: Reverse the digits of an integer n. Keep the sign intact. E.g. 1234 -> 4321, -123 -> -321. Avoid overflow (if it overflows 32-bit signed integer range, return 0).

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Math Manipulation pattern.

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
