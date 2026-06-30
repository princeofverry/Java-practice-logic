# 094 - Spiral Matrix

## Difficulty
Medium

## Problem Description
Return all elements of a matrix in spiral order. Traversing bounds: top-right-bottom-left loop.

## Input Format
int[][] matrix.

## Output Format
List<Integer> elements.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}
```
**Output:**
```text
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

## Hints
<details>
<summary>Hint 1</summary>
Establish boundary variables: left, right, top, bottom
</details>

<details>
<summary>Hint 2</summary>
Loop, updating boundaries and checking overlap bounds at each turn
</details>

<details>
<summary>Hint 3</summary>
Add elements as you walk boundaries
</details>


