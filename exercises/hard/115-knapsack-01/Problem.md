# 115 - 0/1 Knapsack Problem

## Difficulty
Hard

## Problem Description
Maximize value of items placed inside a knapsack with weight limit capacity. Each item has a weight and a value.

## Input Format
int[] weights, int[] values, int capacity.

## Output Format
int maxValue.

## Constraints
capacity <= 10^4

## Examples
### Example 1
**Input:**
```text
{"weights": [1, 2, 3], "values": [10, 15, 40], "capacity": 6}
```
**Output:**
```text
65
```

## Hints
<details>
<summary>Hint 1</summary>
Use 1D dp array for space optimization to track max value at each capacity weight limit
</details>

<details>
<summary>Hint 2</summary>
Iterate items, then capacity backwards from max down to current weight
</details>

<details>
<summary>Hint 3</summary>
Condition: dp[w] = max(dp[w], dp[w - weight] + value)
</details>


