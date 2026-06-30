# 097 - Find All Duplicates

## Difficulty
Medium

## Problem Description
Find all duplicates in an array of size N where elements are in range [1, N] in O(N) time and O(1) extra space.

## Input Format
int[] nums.

## Output Format
List<Integer> duplicates.

## Constraints
1 <= nums.length <= 10^5

## Examples
### Example 1
**Input:**
```text
{"nums": [4, 3, 2, 7, 8, 2, 3, 1]}
```
**Output:**
```text
[2, 3]
```

## Hints
<details>
<summary>Hint 1</summary>
Use elements as indices (subtracting 1) to mark visited positions
</details>

<details>
<summary>Hint 2</summary>
Negate value at index to mark it visited
</details>

<details>
<summary>Hint 3</summary>
If value at target index is already negative, we found a duplicate
</details>


