# 069 - Best Time to Buy and Sell Stock

## Difficulty
Easy

## Problem Description
Given stock prices where prices[i] is the price on day i. Find maximum profit you can achieve by buying on one day and selling in the future. Return 0 if no profit is possible.

## Input Format
int[] prices.

## Output Format
int maxProfit.

## Constraints
prices is not null

## Examples
### Example 1
**Input:**
```text
{"prices": [7, 1, 5, 3, 6, 4]}
```
**Output:**
```text
5
```

## Hints
<details>
<summary>Hint 1</summary>
Track the minimum purchase price seen so far
</details>

<details>
<summary>Hint 2</summary>
Calculate profit on each day relative to that minimum price
</details>

<details>
<summary>Hint 3</summary>
Maximize overall profit
</details>


