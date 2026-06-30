# 085 - Move Zeroes

## Difficulty
Medium

## Problem Description
Move all zeroes to the end of an array while maintaining relative order of non-zero elements. Modify array in-place and return it.

## Input Format
int[] nums.

## Output Format
int[] modified.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"nums": [0, 1, 0, 3, 12]}
```
**Output:**
```text
[1, 3, 12, 0, 0]
```

## Hints
<details>
<summary>Hint 1</summary>
Use a write pointer starting at index 0
</details>

<details>
<summary>Hint 2</summary>
Over-write index values with non-zero elements
</details>

<details>
<summary>Hint 3</summary>
Fill remaining slots with zeroes
</details>


