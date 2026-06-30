# 086 - Product of Array Except Self

## Difficulty
Medium

## Problem Description
Calculate product of all elements in array except self. Do not use division. Time complexity must be O(N) and space complexity O(1) (excluding output array).

## Input Format
int[] nums.

## Output Format
int[] result.

## Constraints
2 <= nums.length <= 10^5

## Examples
### Example 1
**Input:**
```text
{"nums": [1, 2, 3, 4]}
```
**Output:**
```text
[24, 12, 8, 6]
```

## Hints
<details>
<summary>Hint 1</summary>
Run first loop to compute prefix products
</details>

<details>
<summary>Hint 2</summary>
Run second loop backwards to compute suffix products dynamically
</details>

<details>
<summary>Hint 3</summary>
Multiply prefix and suffix values in-place
</details>


