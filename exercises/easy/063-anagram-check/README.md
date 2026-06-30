# README: 063 - Anagram Check

## Problem Understanding
The goal is to solve: Check if two strings are anagrams of each other (contain exact same characters in different orders). Ignore casing. Null inputs return false.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Frequency Hash / Array Map pattern.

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
