# 087 - Kadane's Algorithm

## Difficulty
Medium

## Problem Description
Find the contiguous subarray with the largest sum and return its sum.

## Input Format
int[] nums.

## Output Format
int maxSubarraySum.

## Constraints
1 <= nums.length <= 10^5

## Examples
### Example 1
**Input:**
```text
{"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4]}
```
**Output:**
```text
6
```

## Hints
<details>
<summary>Hint 1</summary>
For each element, decide if you should start new subarray or extend current
</details>

<details>
<summary>Hint 2</summary>
currentMax = max(num, currentMax + num)
</details>

<details>
<summary>Hint 3</summary>
Track global maximum
</details>


