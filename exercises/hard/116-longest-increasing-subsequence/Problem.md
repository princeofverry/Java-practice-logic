# 116 - Longest Increasing Subsequence (LIS)

## Difficulty
Hard

## Problem Description
Find the length of the longest increasing subsequence in an integer array. Time complexity goal is O(N log N).

## Input Format
int[] nums.

## Output Format
int lisLength.

## Constraints
1 <= nums.length <= 10^5

## Examples
### Example 1
**Input:**
```text
{"nums": [10, 9, 2, 5, 3, 7, 101, 18]}
```
**Output:**
```text
4
```

## Hints
<details>
<summary>Hint 1</summary>
Use tails array to store smallest tail of all increasing subsequences seen so far
</details>

<details>
<summary>Hint 2</summary>
Use binary search to find replacement point in tails array
</details>

<details>
<summary>Hint 3</summary>
If element is larger than all tails, extend size by 1
</details>


