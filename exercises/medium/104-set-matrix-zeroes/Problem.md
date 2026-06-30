# 104 - Set Matrix Zeroes

## Difficulty
Medium

## Problem Description
If an element in an M x N matrix is 0, set its entire row and column to 0. Modify in-place and return the matrix.

## Input Format
int[][] matrix.

## Output Format
int[][] modified.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"matrix": [[1, 1, 1], [1, 0, 1], [1, 1, 1]]}
```
**Output:**
```text
[[1, 0, 1], [0, 0, 0], [1, 0, 1]]
```

## Hints
<details>
<summary>Hint 1</summary>
Use the first row and first column as state markers to track if rows/columns should be zeroed
</details>

<details>
<summary>Hint 2</summary>
Check first row and first column state separately first
</details>

<details>
<summary>Hint 3</summary>
Apply updates backwards using row and column markers
</details>


