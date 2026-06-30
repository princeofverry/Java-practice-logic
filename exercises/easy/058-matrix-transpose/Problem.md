# 058 - Matrix Transpose

## Difficulty
Easy

## Problem Description
Transpose a matrix (swap rows with columns). Return empty matrix if input is null or empty.

## Input Format
int[][] matrix.

## Output Format
int[][] transposed.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"matrix": [[1, 2, 3], [4, 5, 6]]}
```
**Output:**
```text
[[1, 4], [2, 5], [3, 6]]
```

## Hints
<details>
<summary>Hint 1</summary>
The dimensions of the transposed matrix are columns x rows
</details>

<details>
<summary>Hint 2</summary>
Map index from matrix[i][j] to transposed[j][i]
</details>

<details>
<summary>Hint 3</summary>
Iterate rows first, then columns
</details>


