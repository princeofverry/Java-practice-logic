# 081 - Two Sum

## Difficulty
Medium

## Problem Description
Find indices of two numbers in an array that add up to a specific target. Return an array of size 2 containing the indices. You may assume that each input has exactly one solution.

## Input Format
int[] nums, int target.

## Output Format
int[] indices.

## Constraints
2 <= nums.length <= 10^4

## Examples
### Example 1
**Input:**
```text
{"nums": [2, 7, 11, 15], "target": 9}
```
**Output:**
```text
[0, 1]
```

## Hints
<details>
<summary>Hint 1</summary>
Try to find complement = target - nums[i]
</details>

<details>
<summary>Hint 2</summary>
Use a HashMap to store values and their index for O(1) lookup
</details>

<details>
<summary>Hint 3</summary>
Scan the array once
</details>


