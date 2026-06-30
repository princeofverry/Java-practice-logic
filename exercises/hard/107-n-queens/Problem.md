# 107 - N-Queens Problem

## Difficulty
Hard

## Problem Description
Solve the N-Queens puzzle: place N chess queens on an N x N chessboard so that no two queens attack each other. Return all distinct board configurations. Queen is 'Q' and empty is '.'.

## Input Format
int n.

## Output Format
List<List<String>> configurations.

## Constraints
1 <= n <= 9

## Examples
### Example 1
**Input:**
```text
{"n": 4}
```
**Output:**
```text
[['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]
```

## Hints
<details>
<summary>Hint 1</summary>
Place queens row by row recursively
</details>

<details>
<summary>Hint 2</summary>
Use a 1D array where index is row and value is column to track positions
</details>

<details>
<summary>Hint 3</summary>
Verify diagonal conflicts by check abs(col1 - col2) == abs(row1 - row2)
</details>


