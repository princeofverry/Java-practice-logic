# README: 053 - Count Character Case-Insensitive

## Problem Understanding
The goal is to solve: Count occurrences of char c in string s case-insensitively. E.g. ('hello', 'L') -> 2. Null s returns 0.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with String Iteration pattern.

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
