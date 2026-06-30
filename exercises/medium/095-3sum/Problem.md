# 095 - 3Sum

## Difficulty
Medium

## Problem Description
Find all unique triplets in an array that sum to 0. Duplicate triplets must not be returned.

## Input Format
int[] nums.

## Output Format
List<List<Integer>> triplets.

## Constraints
3 <= nums.length <= 3000

## Examples
### Example 1
**Input:**
```text
{"nums": [-1, 0, 1, 2, -1, -4]}
```
**Output:**
```text
[[-1, -1, 2], [-1, 0, 1]]
```

## Hints
<details>
<summary>Hint 1</summary>
Sort the array first to apply two pointers
</details>

<details>
<summary>Hint 2</summary>
Fix first element nums[i] and run Two Pointers for target = -nums[i]
</details>

<details>
<summary>Hint 3</summary>
Skip identical elements to prevent duplicates
</details>


