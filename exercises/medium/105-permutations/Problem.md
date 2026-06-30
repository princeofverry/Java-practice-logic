# 105 - Permutations

## Difficulty
Medium

## Problem Description
Generate all possible permutations of an array of unique integers. Return a list of lists of integers.

## Input Format
int[] nums.

## Output Format
List<List<Integer>> permutations.

## Constraints
nums size <= 8

## Examples
### Example 1
**Input:**
```text
{"nums": [1, 2, 3]}
```
**Output:**
```text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
```

## Hints
<details>
<summary>Hint 1</summary>
Use recursive backtracking approach
</details>

<details>
<summary>Hint 2</summary>
Maintain a temporary list to track current permutation path
</details>

<details>
<summary>Hint 3</summary>
Add to results when temporary list reaches array length
</details>


