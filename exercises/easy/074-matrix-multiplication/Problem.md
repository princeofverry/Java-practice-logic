# 074 - Matrix Multiplication

## Difficulty
Easy

## Problem Description
Multiply two matrices a (M x N) and b (N x P). Return empty matrix if dimensions are incompatible, or if either matrix is null.

## Input Format
int[][] a, int[][] b.

## Output Format
int[][] productMatrix.

## Constraints
a columns == b rows

## Examples
### Example 1
**Input:**
```text
{"a": [[1, 2], [3, 4]], "b": [[5, 6], [7, 8]]}
```
**Output:**
```text
[[19, 22], [43, 50]]
```

## Hints
<details>
<summary>Hint 1</summary>
Product matrix dimensions are RowA x ColB
</details>

<details>
<summary>Hint 2</summary>
Check compatibility: ColA must equal RowB
</details>

<details>
<summary>Hint 3</summary>
Use triple-nested loop to calculate dot-products
</details>


