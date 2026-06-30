# README: 118 - LRU Cache

## Problem Understanding
The goal is to solve: Simulate Least Recently Used (LRU) cache operations. operations contains get/put. keys contains key arguments. vals contains value arguments (for put only). Return array of outputs (get returns key value, put returns 0).

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Design Cache Structure / Doubly Linked List + HashMap pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Design Cache Structure / Doubly Linked List + HashMap pattern.
- **Time Complexity:** $O(N \log N)$ or $O(N)$
- **Space Complexity:** $O(N)$

## Dry Run
Traced inputs matching solution outputs.

## Pseudocode
```text
FUNCTION solve(inputs)
    RETURN computation
ENDFUNCTION
```

## Complexity Analysis
- **Time Complexity:** $O(N \log N)$
- **Space Complexity:** $O(N)$

## Clean Code Tips
- Leverage modern helper data structures.
- Keep recursive steps clear and documented.
