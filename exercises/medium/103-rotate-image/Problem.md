# 103 - Rotate Image

## Difficulty
Medium

## Problem Description
Rotate an N x N matrix by 90 degrees clockwise in-place. Return the modified matrix.

## Input Format
int[][] matrix.

## Output Format
int[][] rotated.

## Constraints
matrix is N x N square

## Examples
### Example 1
**Input:**
```text
{"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}
```
**Output:**
```text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
```

## Hints
<details>
<summary>Hint 1</summary>
Transpose the matrix in-place first (swap matrix[i][j] with matrix[j][i])
</details>

<details>
<summary>Hint 2</summary>
Reverse elements in each row of the transposed matrix
</details>

<details>
<summary>Hint 3</summary>
Allows rotation without extra memory allocation
</details>


