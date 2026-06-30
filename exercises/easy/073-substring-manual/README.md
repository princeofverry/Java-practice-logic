# README: 073 - Substring Manual

## Problem Understanding
The goal is to solve: Check if sub is a substring of s without using s.contains() or s.indexOf(). Return starting index of match, or -1 if not found. If sub is empty, return 0. If s is null or sub is null, return -1.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with String Search / Sliding Window pattern.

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
