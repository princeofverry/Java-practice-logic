# 106 - Sudoku Validator

## Difficulty
Hard

## Problem Description
Validate a 9x9 Sudoku board. Only the filled cells need to be validated according to the Sudoku rules: each row, each column, and each of the 9 3x3 sub-boxes must contain digits 1-9 without repetition. Empty cells are marked with '.'.

## Input Format
char[][] board.

## Output Format
boolean isValid.

## Constraints
board is 9x9

## Examples
### Example 1
**Input:**
```text
{"board": []}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Use a HashSet to record occurrences
</details>

<details>
<summary>Hint 2</summary>
Create string keys to distinguish rows, columns, and 3x3 blocks
</details>

<details>
<summary>Hint 3</summary>
i / 3 and j / 3 maps coordinate to the correct subgrid
</details>


