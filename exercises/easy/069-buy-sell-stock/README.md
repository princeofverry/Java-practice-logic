# README: 069 - Best Time to Buy and Sell Stock

## Problem Understanding
The goal is to solve: Given stock prices where prices[i] is the price on day i. Find maximum profit you can achieve by buying on one day and selling in the future. Return 0 if no profit is possible.

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with Kadane's variation / Min Tracking pattern.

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
