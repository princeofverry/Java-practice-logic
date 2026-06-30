# 089 - Prefix Sum Query

## Difficulty
Medium

## Problem Description
Given an array, evaluate sum queries over index ranges [left, right] in O(1) per query. Queries are represented as 2D array of queries [[l1, r1], [l2, r2]].

## Input Format
int[] nums, int[][] queries.

## Output Format
int[] queryAnswers.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"nums": [-2, 0, 3, -5, 2, -1], "queries": [[0, 2], [2, 5], [0, 5]]}
```
**Output:**
```text
[1, -1, -3]
```

## Hints
<details>
<summary>Hint 1</summary>
Pre-calculate standard prefix sums array
</details>

<details>
<summary>Hint 2</summary>
Sum of elements from left to right is prefix[right + 1] - prefix[left]
</details>

<details>
<summary>Hint 3</summary>
Handle boundary index validation checks
</details>


