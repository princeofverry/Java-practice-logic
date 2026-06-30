# 059 - Pascal's Triangle

## Difficulty
Easy

## Problem Description
Generate Pascal's triangle of size numRows. Return a list of lists of integers. Return empty list if numRows <= 0.

## Input Format
int numRows.

## Output Format
List<List<Integer>> triangle.

## Constraints
numRows <= 30

## Examples
### Example 1
**Input:**
```text
{"numRows": 5}
```
**Output:**
```text
[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
```

## Hints
<details>
<summary>Hint 1</summary>
Each row's first and last element is always 1
</details>

<details>
<summary>Hint 2</summary>
Intermediate elements are the sum of the two elements directly above it
</details>

<details>
<summary>Hint 3</summary>
Iterate row by row, building the lists sequentially
</details>


