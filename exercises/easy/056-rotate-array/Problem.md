# 056 - Rotate Array

## Difficulty
Easy

## Problem Description
Rotate an array to the right by k steps. Handle k larger than array size. Modifies in-place, return the modified array. Return null if null.

## Input Format
int[] arr, int k.

## Output Format
int[] rotated.

## Constraints
k >= 0

## Examples
### Example 1
**Input:**
```text
{"arr": [1, 2, 3, 4, 5, 6, 7], "k": 3}
```
**Output:**
```text
[5, 6, 7, 1, 2, 3, 4]
```

## Hints
<details>
<summary>Hint 1</summary>
Use modulo operator: k = k % length
</details>

<details>
<summary>Hint 2</summary>
Reverse the entire array
</details>

<details>
<summary>Hint 3</summary>
Reverse first k elements, then reverse the remaining elements
</details>


