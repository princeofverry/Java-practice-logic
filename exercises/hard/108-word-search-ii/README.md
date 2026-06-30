# README: 108 - Word Search II

## Problem Understanding
The goal is to solve: Given a 2D board of characters and a list of words from a dictionary, find all words on the board. Words can be constructed from sequentially adjacent cells.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Backtracking + Trie pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal Backtracking + Trie pattern.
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
