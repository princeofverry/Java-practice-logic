# 051 - Binary Search

## Difficulty
Easy

## Problem Description
Find the index of target in a sorted array using binary search. If target not found or array is null, return -1.

## Input Format
int[] arr, int target.

## Output Format
int index.

## Constraints
arr is sorted in ascending order

## Examples
### Example 1
**Input:**
```text
{"arr": [2, 5, 8, 12, 16], "target": 8}
```
**Output:**
```text
2
```

## Hints
<details>
<summary>Hint 1</summary>
Calculate mid = low + (high - low) / 2 to avoid overflow
</details>

<details>
<summary>Hint 2</summary>
Adjust boundaries (low/high) based on comparison with mid
</details>

<details>
<summary>Hint 3</summary>
Loop until low > high
</details>


