# 102 - Gas Station

## Difficulty
Medium

## Problem Description
Find the starting gas station's index if you can travel clockwise around the circular route once. Otherwise, return -1.

## Input Format
int[] gas, int[] cost.

## Output Format
int startIndex.

## Constraints
gas.length == cost.length

## Examples
### Example 1
**Input:**
```text
{"gas": [1, 2, 3, 4, 5], "cost": [3, 4, 5, 1, 2]}
```
**Output:**
```text
3
```

## Hints
<details>
<summary>Hint 1</summary>
Total gas must be >= total cost to complete the circle
</details>

<details>
<summary>Hint 2</summary>
If tank becomes negative at station i, index i cannot be the start
</details>

<details>
<summary>Hint 3</summary>
Reset start station to i+1 and clear tank when tank drops below zero
</details>


