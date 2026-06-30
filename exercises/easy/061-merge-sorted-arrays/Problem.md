# 061 - Merge Sorted Arrays

## Difficulty
Easy

## Problem Description
Merge two sorted arrays into a new sorted array. Return empty array if both are null or empty. If one is null, return copy of the other.

## Input Format
int[] a, int[] b.

## Output Format
int[] merged.

## Constraints
a and b are sorted

## Examples
### Example 1
**Input:**
```text
{"a": [1, 3, 5], "b": [2, 4, 6]}
```
**Output:**
```text
[1, 2, 3, 4, 5, 6]
```

## Hints
<details>
<summary>Hint 1</summary>
Use two pointers tracking current positions in array a and array b
</details>

<details>
<summary>Hint 2</summary>
Compare values and insert smaller element into the merged array
</details>

<details>
<summary>Hint 3</summary>
Clean up leftover elements
</details>


