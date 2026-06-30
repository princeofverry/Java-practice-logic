# README: 068 - Second Largest

## Problem Understanding
The goal is to solve: Find the second largest unique value in an array in a single traversal pass. Return Integer.MIN_VALUE if array length < 2 or no second largest exists.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Linear Scan / State Tracking pattern.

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
