# README: 080 - Roman to Integer

## Problem Understanding
The goal is to solve: Convert a Roman numeral string (e.g. 'III', 'LVIII', 'MCMXCIV') to its integer value. Input contains only standard uppercase Roman characters (I, V, X, L, C, D, M).

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Right-to-Left Accumulation / Map pattern.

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
