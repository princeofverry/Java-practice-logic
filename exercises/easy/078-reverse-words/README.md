# README: 078 - Reverse Words

## Problem Understanding
The goal is to solve: Reverse the order of words in a sentence. Ignore multiple spaces between words, trimming ends. E.g. 'the sky is blue' -> 'blue is sky the'. Return empty string if null.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with String Tokenization / Builder pattern.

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
