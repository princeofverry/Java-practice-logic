# README: 092 - Implement Queue using Array

## Problem Understanding
The goal is to solve: Simulate Queue operations using a circular array. ops list contains enqueue, dequeue, or peek. vals list contains arguments (for enqueue only). Return array of outputs (dequeue/peek returns value, enqueue returns 0).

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
