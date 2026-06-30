# 062 - Missing Number

## Difficulty
Easy

## Problem Description
Find the single missing number in an array of size n containing distinct numbers in range [0, n].

## Input Format
int[] nums.

## Output Format
int missing.

## Constraints
n = nums.length

## Examples
### Example 1
**Input:**
```text
{"nums": [3, 0, 1]}
```
**Output:**
```text
2
```

## Hints
<details>
<summary>Hint 1</summary>
Expected sum of range 0 to n is n * (n + 1) / 2
</details>

<details>
<summary>Hint 2</summary>
Calculate actual sum of elements in the array
</details>

<details>
<summary>Hint 3</summary>
Missing number is Expected Sum - Actual Sum
</details>


