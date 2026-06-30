# README: 070 - Remove Excess Spaces

## Problem Understanding
The goal is to solve: Remove multiple spaces and excess whitespace in a string. Convert all intermediate double spaces to single spaces, and trim leading/trailing spaces. Null s returns null.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with String Regex / Filtering pattern.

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
