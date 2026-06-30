# 055 - Remove Duplicates In-place

## Difficulty
Easy

## Problem Description
Remove duplicates from a sorted array in-place. Modify array to put unique elements at the front in order. Return new length. Return 0 if null.

## Input Format
int[] arr.

## Output Format
int uniqueLength.

## Constraints
arr is sorted in ascending order

## Examples
### Example 1
**Input:**
```text
{"arr": [1, 1, 2, 2, 3]}
```
**Output:**
```text
3
```

## Hints
<details>
<summary>Hint 1</summary>
Use a two-pointer technique: read index and write index
</details>

<details>
<summary>Hint 2</summary>
Copy element to write index only if different from previous element
</details>

<details>
<summary>Hint 3</summary>
Increment write index after copying
</details>


