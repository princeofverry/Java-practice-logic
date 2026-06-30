# README: 091 - Implement Stack using Array

## Problem Understanding
The goal is to solve: Simulate Stack operations using a flat array wrapper. ops list contains push, pop, or peek. vals list contains arguments (for push only, others have 0). Return array of outputs (pop/peek returns output, push returns 0).

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Array Emulation pattern.

## Brute Force Approach
Naive approach involves checking all options.
- **Time Complexity:** $O(N^2)$
- **Space Complexity:** $O(1)$

## Optimized Approach
Using the Array Emulation pattern.
- **Time Complexity:** $O(N)$
- **Space Complexity:** $O(1)$

## Dry Run
Traced inputs matching solution outputs.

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
- Use modern Collections interfaces.
- Avoid unnecessary space overheads.
