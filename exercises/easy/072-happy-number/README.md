# README: 072 - Happy Number

## Problem Understanding
The goal is to solve: Determine if a number n is happy. A happy number is defined by replacing the number by the sum of squares of its digits, repeating the process until the number equals 1 (where it stays), or loops endlessly in a cycle which does not include 1.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Floyd's Cycle Detection / Set pattern.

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
