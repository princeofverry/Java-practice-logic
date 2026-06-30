# 090 - Search in Rotated Sorted Array

## Difficulty
Medium

## Problem Description
Find the index of a target value in a rotated sorted array. Binary Search in O(log N) is expected. Return -1 if not found.

## Input Format
int[] nums, int target.

## Output Format
int index.

## Constraints
nums contains unique values

## Examples
### Example 1
**Input:**
```text
{"nums": [4, 5, 6, 7, 0, 1, 2], "target": 0}
```
**Output:**
```text
4
```

## Hints
<details>
<summary>Hint 1</summary>
One half of the rotated array is always sorted
</details>

<details>
<summary>Hint 2</summary>
Identify which half is sorted by comparing low, mid, and high
</details>

<details>
<summary>Hint 3</summary>
Check if target lies within boundary of the sorted half
</details>


